import os
import sys
import tempfile
from flask import Flask, request, jsonify
from faster_whisper import WhisperModel

app = Flask(__name__)

# Enable CORS manually so any local frontend can access it
@app.after_request
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Methods'] = 'GET, POST, OPTIONS'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
    return response

# Lazy-loaded model singleton
model = None

def get_model():
    global model
    if model is None:
        print("[AI Caption Studio] Loading faster-whisper base model on CPU...")
        model = WhisperModel("base", device="cpu", compute_type="int8")
        print("[AI Caption Studio] Model loaded and ready!")
    return model

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "online",
        "engine": "faster_whisper",
        "version": "1.2.1"
    })

@app.route('/transcribe', methods=['POST', 'OPTIONS'])
def transcribe():
    if request.method == 'OPTIONS':
        return ('', 204)
    
    if 'video' not in request.files:
        return jsonify({"error": "No video file provided"}), 400
    
    video_file = request.files['video']
    suffix = os.path.splitext(video_file.filename)[1] or '.mp4'
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp_path = tmp.name
        video_file.save(tmp_path)
    
    try:
        whisper = get_model()
        print(f"[AI Caption Studio] Transcribing {video_file.filename} with word timestamps...")
        segments, info = whisper.transcribe(tmp_path, word_timestamps=True, vad_filter=True)
        
        words_list = []
        full_text = []
        for segment in segments:
            full_text.append(segment.text.strip())
            if segment.words:
                for w in segment.words:
                    word_clean = w.word.strip()
                    if word_clean:
                        words_list.append({
                            "word": word_clean,
                            "start": round(w.start, 2),
                            "end": round(w.end, 2),
                            "confidence": round(w.probability, 2)
                        })
            else:
                # Fallback if words not split
                words = segment.text.strip().split()
                if words:
                    duration = max(0.2, segment.end - segment.start)
                    w_dur = duration / len(words)
                    for i, wd in enumerate(words):
                        words_list.append({
                            "word": wd,
                            "start": round(segment.start + i * w_dur, 2),
                            "end": round(segment.start + (i + 1) * w_dur, 2),
                            "confidence": 0.95
                        })
        
        print(f"[AI Caption Studio] Done! Transcribed {len(words_list)} words in {info.language} ({info.duration:.1f}s).")
        return jsonify({
            "language": info.language,
            "duration": round(info.duration, 2),
            "text": " ".join(full_text).strip(),
            "words": words_list
        })
    except Exception as e:
        print(f"[AI Caption Studio] Error: {e}")
        return jsonify({"error": str(e)}), 500
    finally:
        if os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except:
                pass

if __name__ == '__main__':
    port = 5000
    print("="*60)
    print(" ⚡ AI Viral Caption Studio - Local Transcription Server")
    print(f" Server running at: http://127.0.0.1:{port}")
    print("="*60)
    app.run(host='127.0.0.1', port=port, debug=False)
