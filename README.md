# Chat With Any PDF (Local Ollama + LangChain)

A Streamlit app that lets you upload multiple PDF files and chat with their content.

This project uses:
- LangChain for retrieval and conversation chain orchestration
- FAISS for local vector storage
- Ollama embeddings for document vectors (default: `qwen3-embedding:4b`)
- Ollama chat model for answers (default: `mistral`)
- Streamlit for UI

## Features

- Upload multiple PDFs
- Extract and chunk PDF text
- Build local embeddings and vector index
- Ask questions in a chat-style interface
- Fully local embedding + local chat model support

## Project Structure

- `app.py`: Main Streamlit application
- `htmlTemplates.py`: Chat UI templates and styles
- `requirements.txt`: Python dependencies
- `.env`: Environment configuration (local only)
- `data/`: Optional folder for PDFs

## Requirements

- Python 3.10+
- Ollama installed and running
- Models pulled in Ollama:
  - `qwen3-embedding:4b`
  - `mistral`

## Setup

1. Create and activate virtual environment (if not already done)

PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies

```powershell
pip install -r requirements.txt
```

3. Pull Ollama models

```powershell
ollama pull qwen3-embedding:4b
ollama pull mistral
```

4. Configure environment variables in `.env`

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_EMBED_MODEL=qwen3-embedding:4b
OLLAMA_CHAT_MODEL=mistral
```

## Run

```powershell
streamlit run app.py
```

Then open the local Streamlit URL shown in terminal, upload PDFs, click **Process**, and ask questions.

## Troubleshooting

- If you get model-not-found errors:
  - Verify model names with `ollama list`
  - Pull missing model with `ollama pull <model-name>`

- If the app says conversation is not initialized:
  - Upload PDFs and click **Process** before asking questions

- If Ollama connection fails:
  - Make sure Ollama is running
  - Verify `OLLAMA_BASE_URL` in `.env`

## Notes

- The app currently uses `ConversationBufferMemory` and `ConversationalRetrievalChain` from `langchain_classic` to match installed package compatibility.
- FAISS index is in-memory for the current app session.
