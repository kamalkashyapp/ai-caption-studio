# ⚡ AI Viral Caption Studio (Trending Hormozi / Claude Style)

AI Viral Caption Studio is a web-based video captioning tool that creates word-by-word animated captions for Instagram Reels, YouTube Shorts, and TikToks. 

Video export and hardcoded rendering happens **100% inside your browser** (HTML5 Canvas + MediaRecorder), and AI voice-to-text is powered by **Free Groq Cloud Whisper-large-v3** (~0.5s ultra-fast transcription).

---

## 🚀 How to Host It 100% FREE Online

### Method 1: Deploy on Vercel (Recommended — Takes 2 Minutes)

1. **Upload Code to GitHub:**
   - Create a new free repository on [GitHub](https://github.com/new) named `ai-caption-studio`.
   - Push all files from this folder to your repository:
     ```bash
     git init
     git add .
     git commit -m "Initial commit"
     git branch -M main
     git remote add origin https://github.com/YOUR_USERNAME/ai-caption-studio.git
     git push -u origin main
     ```

2. **Deploy on Vercel:**
   - Go to [Vercel](https://vercel.com) and click **"Add New..."** -> **"Project"**.
   - Select your `ai-caption-studio` GitHub repository and click **Deploy**.
   - *(Optional for Public Auto-Transcribe without user keys)*: Under **Environment Variables**, add:
     - Name: `GROQ_API_KEY`
     - Value: `gsk_your_groq_api_key_here`
   - Click **Deploy**! You will get an instant live HTTPS domain: `https://your-caption-studio.vercel.app`.

---

### Method 2: Deploy on GitHub Pages (100% Free Static Hosting)

1. Push your repository to GitHub.
2. In your GitHub repository, go to **Settings** -> **Pages**.
3. Under **Branch**, select `main` and folder `/ (root)`, then click **Save**.
4. Within 1 minute, your site is live at: `https://YOUR_USERNAME.github.io/ai-caption-studio/`.
5. Users can enter their free Groq API key once in the **⚡ AI Settings** modal in the top header.

---

## 🔑 How to Get a Free Groq Cloud API Key (10 Seconds)

1. Visit [Groq Console Keys](https://console.groq.com/keys).
2. Sign in with Google / GitHub.
3. Click **"Create API Key"**, give it any name, and copy the key starting with `gsk_...`.
4. Open your Caption Studio website, click **⚡ AI Settings** in the top header, paste the key, and click **Save Settings**!
5. *Enjoy 200x speed Whisper AI transcription for free forever!*

---

## 💻 Running Locally (Offline Mode)

You can also run the studio completely offline on your computer:
1. Double-click `run_studio.bat` to launch the local Faster-Whisper Python server.
2. Open `index.html` in your browser.
