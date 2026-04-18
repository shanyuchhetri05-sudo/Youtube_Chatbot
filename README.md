# 🎥 YouTube RAG Chatbot

> Ask questions about any YouTube video using AI.

![Python](https://img.shields.io/badge/Python-3.9+-3B82F6?style=flat-square&logo=python&logoColor=white)
![uv](https://img.shields.io/badge/uv-package_manager-DE5FE9?style=flat-square)
![Gemini](https://img.shields.io/badge/Google_Gemini-F59E0B?style=flat-square&logo=google&logoColor=white)

---

## How It Works

1. Fetches the YouTube video transcript
2. Splits it semantically using `SemanticChunker`
3. Stores chunks in ChromaDB (local vector store)
4. Retrieves relevant chunks for your query
5. Gemini answers **only from the transcript**

---

## Setup

**1. Install [uv](https://docs.astral.sh/uv/) if you haven't:**
```bash
# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**2. Clone and install dependencies:**
```bash
git clone https://github.com/your-username/youtube-rag-chatbot.git
cd youtube-rag-chatbot
uv sync
```

**3. Create a `.env` file:**
```env
GOOGLE_API_KEY=your_google_gemini_api_key_here
```
> Get a free key at [aistudio.google.com](https://aistudio.google.com)

---

## Usage

```bash
uv run main.py
```

```
🔗 Enter Youtube URL:  https://www.youtube.com/watch?v=...
🕹️ Enter Query:        What is this video about?
🤖 AI: ...
```

---

## Project Structure

```
Youtube_Chatbot/
├── main.py            # Entry point
├── pyproject.toml     # Dependencies
├── uv.lock            # Lock file (commit this)
├── .env               # API keys (never commit!)
├── .python-version    # Pinned Python version
└── chroma_db/         # Auto-created vector store
```

---

## Known Issues

| Error | Fix |
|-------|-----|
| `HTTP 400 Bad Request` | Use `add_video_info=False` in `YoutubeLoader` |
| `'YouTubeTranscriptApi' has no attribute 'list_transcripts'` | Run `uv add "youtube-transcript-api<1.0.0"` |
| `NameError: TranscriptDocument is not defined` | Add `sys.exit(1)` in the `except` block |
| No transcript found | Video has captions disabled — try a different video |

---

## Tech Stack

`LangChain` · `Google Gemini` · `ChromaDB` · `HuggingFace` · `uv`
