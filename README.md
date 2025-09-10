# 🛠️ Plumbing Guide RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that answers home plumbing questions using a local knowledge base and a Groq-powered LLM. It supports short-term conversational memory and loads a prebuilt Chroma vectorstore for fast retrieval.

## Features
- **RAG over local KB**: Retrieves relevant chunks from your `data/` docs (TXT/PDF) via ChromaDB.
- **LLM**: Uses Groq models through `langchain-groq` interface.
- **Short-term memory**: Keeps the last few turns for conversational context.
- **System style**: Safety-conscious, practical plumbing guidance with step-by-step tips.
- **Prebuilt KB loading**: App loads existing vectorstore; ingestion is a one-time step.

## Project structure
```
plumbing_rag_chatbot/
├─ data/                       # Place plumbing docs (txt, pdf) here
├─ src/
│  ├─ app.py                   # Gradio app entry
│  ├─ chains/
│  │  └─ rag_chain.py          # RAG chain definition and system prompt
│  ├─ config.py                # Paths and model config
│  ├─ ingestion/
│  │  ├─ embed_kb.py           # One-time KB embedding script
│  │  └─ embed_memory.py       # Long-term memory vectorstore helper
│  ├─ llm/
│  │  └─ groq_llm.py           # Groq LLM wrapper
│  └─ memory/
│     ├─ short_term.py         # Short-term memory (buffer window)
│     └─ long_term.py          # Long-term retriever (currently unused)
├─ vectorstore/
│  └─ kb/                      # Persisted Chroma DB for KB (created after ingestion)
└─ README.md
```

## Prerequisites
- Python 3.11+
- A Groq API key in your environment
- Windows users: we auto-detect encodings; requires `chardet` (already added to deps)

## Quick start
1) Create and activate a virtual environment (recommended)
```bash
python -m venv .venv
.venv\Scripts\activate
```

2) Clone repo and install dependencies
```bash
 git clone git@github.com:uzair958/Plumbing-Guider.git
 cd plumbing_rag_chatbot
 pip install -r requirements.txt
```

3) Set environment variables
- Create a `.env` file in repo root or export variables via shell.
```
GROQ_API_KEY=your_groq_api_key
```

4) Ingest the knowledge base (one-time)
- Put your plumbing docs into `plumbing_rag_chatbot/data/` (supports `.txt` and `.pdf`).
- Run ingestion from the repo root so package imports resolve:
```bash
python -m src.ingestion.embed_kb
```
This will create a Chroma DB at `plumbing_rag_chatbot/vectorstore/kb/`.

5) Run the app (loads existing vectorstore; does NOT rebuild)
```bash
python -m src.app
```
Gradio will print a local URL. Open it in your browser to chat.

## Configuration
- Edit `src/config.py` to adjust:
  - `EMBEDDING_MODEL` (default: `sentence-transformers/all-MiniLM-L6-v2`)
  - `KB_VECTORSTORE_DIR` (default: `vectorstore/kb`)
  - `DATA_DIR` (default: `data`)

## Memory behavior
- **Short-term memory (enabled)**: `ConversationBufferWindowMemory` with `k=5`, keyed as `chat_history`. It maintains context across turns within a session.
- **Long-term memory (commented/out by default)**: The scaffolding exists in `src/memory/long_term.py` and `src/ingestion/embed_memory.py`. It can store chat snippets to a separate `vectorstore/memory` and retrieve them, but it is currently not wired into the RAG chain.
  - To enable later:
    - Wire `get_long_term_retriever()` into `rag_chain.py` and combine with the KB retriever.
    - Optionally re-enable `add_to_memory(...)` calls in `src/app.py` to persist user/bot messages.

## Troubleshooting
- ImportError: `No module named 'src'` → Always run modules from the project root using `python -m src.<module>`.
- UnicodeDecodeError during ingestion → Encoding auto-detection is enabled for `.txt`. Ensure `chardet` is installed (included in deps). If errors persist, convert problematic files to UTF-8.
- `Missing input keys: {'chat_history'}` → The app now passes the correct inputs; ensure you’re running the latest code.
- `chat_history should be a list of base messages` → Resolved by aligning prompt and memory. Pull latest changes.
- `multiple output keys` during memory save → Resolved by setting `output_key='answer'` in short-term memory. Pull latest changes.

## Customization
- Update the system prompt in `src/chains/rag_chain.py` to change tone, safety policies, or style.
- Change retrieval `k` in `rag_chain.py` via `as_retriever(search_kwargs={"k": 3})`.
- Swap embedding model in `src/config.py`.


