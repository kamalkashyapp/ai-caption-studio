// Vercel Serverless Function: Proxy to Groq Cloud Whisper API
// Allows hosting on Vercel with a single environment variable GROQ_API_KEY
// so visitors can use AI transcription with zero client-side setup!

export const config = {
  api: {
    bodyParser: false, // Stream raw multipart form-data directly to Groq
    responseLimit: false,
  },
  maxDuration: 60,
};

export default async function handler(req, res) {
  // Set CORS headers so any frontend can connect
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Authorization');

  if (req.method === 'OPTIONS') {
    return res.status(204).end();
  }

  if (req.method === 'GET') {
    return res.status(200).json({
      status: 'online',
      provider: 'Groq Cloud Whisper-large-v3',
      configured: Boolean(process.env.GROQ_API_KEY),
    });
  }

  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const apiKey = process.env.GROQ_API_KEY || (req.headers.authorization || '').replace('Bearer ', '').trim();
  if (!apiKey) {
    return res.status(400).json({
      error: 'GROQ_API_KEY not found. Set it in Vercel Environment Variables or pass it in Authorization header.'
    });
  }

  try {
    const contentType = req.headers['content-type'];
    const groqRes = await fetch('https://api.groq.com/openai/v1/audio/transcriptions', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${apiKey}`,
        'Content-Type': contentType,
      },
      body: req,
      duplex: 'half'
    });

    const data = await groqRes.json();
    return res.status(groqRes.status).json(data);
  } catch (error) {
    console.error('Groq proxy error:', error);
    return res.status(500).json({ error: error.message });
  }
}