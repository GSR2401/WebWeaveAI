### WebWeaveAI

Build a Retrieval-Augmented Generation (RAG) chat agent that crawls web pages, indexes the content into a vector store, and answers questions using an LLM.

---

## Features

- Web crawling to markdown
- Vector store via ChromaDB
- LLMs: OpenAI or local (Ollama)
- Document parsing and node indexing
- Simple RAG chat interface

---

## Quickstart

1) Environment
- Python 3.11 recommended
- Set your OpenAI key: `export OPENAI_API_KEY="your_key"`

2) Install (venv + pip)
```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -e .
python -m pip install -U pip setuptools wheel
python -m pip install \
  chromadb==0.6.3 crawl4ai==0.4.248 nest-asyncio==1.6.0 \
  pydantic==2.10.6 pymongo==4.11.1 \
  "llama-index==0.12.16" \
  "llama-index-embeddings-huggingface>=0.3.0,<0.4.0" \
  "llama-index-llms-openai>=0.3.0,<0.4.0" \
  "llama-index-llms-ollama>=0.3.0,<0.4.0" \
  "llama-index-program-openai>=0.3.0,<0.4.0" \
  "llama-index-vector-stores-chroma>=0.3.0,<0.4.0"
python -m playwright install chromium
```

3) Run the example
```bash
python dragai/example.py
```

The example will crawl a URL, index it into Chroma at `storage/chroma`, and answer a sample question.

---

## Programmatic Usage
See `dragai/example.py` for a minimal end‑to‑end script that:
- Crawls a page into `data/`
- Creates a Chroma storage and index
- Configures an OpenAI LLM
- Builds the index and runs a query
