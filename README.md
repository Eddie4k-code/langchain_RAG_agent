# doc_rag

A simple Retrieval-Augmented Generation (RAG) pipeline for document ingestion, chunking, embedding, and search using Python, LangChain, OpenAI, and Pinecone.

## Features
- Crawl and extract website content
- Chunk documents for embedding
- Generate embeddings with OpenAI
- Store and search embeddings in Pinecone

## Quick Start
1. Clone the repository
2. Create a virtual environment and install dependencies
3. Set up your `.env` file with API keys
4. Run the ingestion script:
   ```bash
   python ingestion.py
   ```

## Requirements
- Python 3.13+
- API keys for OpenAI and Pinecone

## Project Structure
- `ingestion.py` — Main ingestion pipeline
- `backend/` — Backend logic
- `logger.py` — Logging utility

