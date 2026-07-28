# YouTube Video Q&A Bot

Ask questions about any YouTube video and get answers based on its transcript. Powered by Google Gemini and LangChain.

## Features

- Paste any YouTube URL and ask questions about its content
- Supports English and Hindi transcripts
- Chat history for follow-up questions
- Clean, centered UI
- Deployable to Vercel

## Tech Stack

- **Backend:** FastAPI, LangChain, Google Gemini
- **Frontend:** Vanilla HTML/CSS/JS
- **Vector Store:** FAISS
- **Deployment:** Vercel

## Prerequisites

- Python 3.9+
- A Google Gemini API key

## Setup

1. Clone the repo:
   ```bash
   git clone https://github.com/Chandan11232/video_summarization.git
   cd video_summarization
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file and add your API key:
   ```
   GOOGLE_API_KEY=your_google_gemini_api_key
   ```

4. Run the app:
   ```bash
   python main.py
   ```

5. Open `http://localhost:8501` in your browser.

## Deployment (Vercel)

1. Push to GitHub
2. Go to [vercel.com](https://vercel.com) → New Project
3. Import the GitHub repo
4. Add `GOOGLE_API_KEY` as an environment variable
5. Deploy

## Project Structure

```
video_summarization/
├── main.py              # FastAPI app (local entry point)
├── api/
│   └── index.py         # FastAPI app (Vercel entry point)
├── static/
│   └── index.html       # Frontend UI
├── requirements.txt
├── vercel.json
├── .env.example
└── .gitignore
```
