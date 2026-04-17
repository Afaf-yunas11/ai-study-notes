# Smart Study Notes Assistant

FastAPI + Streamlit + LangChain pipeline that turns raw notes into cleaned text, summaries, simplified explanations, and multiple-choice quizzes. LLM calls use **Groq** (`langchain-groq`).

## Setup

1. Clone the repository.

2. Create a virtual environment and install:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   python -m pip install -e .
   ```

3. Copy `.env.example` to `.env` and set your [Groq API key](https://console.groq.com/keys):

   ```env
   GROQ_API_KEY=your_key_here
   ```

   Optional: `GROQ_MODEL` (default `llama-3.3-70b-versatile`).

## Run

**API** (terminal 1):

```bash
uvicorn smart_study_notes.api.main:app --reload --host 127.0.0.1 --port 8000
```

**Streamlit** (terminal 2):

```bash
streamlit run streamlit_app.py
```

By default the UI calls `http://127.0.0.1:8000`. To run the pipeline inside Streamlit only (no separate API process):

```bash
set STUDY_USE_LOCAL_PIPELINE=1
streamlit run streamlit_app.py
```

## API

- `GET /health` — health check  
- `POST /api/v1/process` — JSON body: `{ "notes": "...", "mode": "quick" | "exam" | "learn" }`

## License

Add a license file if you publish publicly.
