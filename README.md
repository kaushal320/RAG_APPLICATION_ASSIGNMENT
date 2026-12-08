# Document Ingestion and Conversational RAG API

A FastAPI backend with two REST APIs: document ingestion and conversational RAG with interview booking.

**Stack:** FastAPI, Qdrant, MongoDB Atlas, Redis, Sentence Transformers (all-MiniLM-L6-v2), Groq (openai/gpt-oss-120b)

## Task checklist

### 1. Document Ingestion API (`POST /documents`)
- [x] Upload `.pdf` or `.txt` files
- [x] Extract text and apply a selectable chunking strategy: `fixed` or `recursive`
- [x] Generate embeddings and store them in Qdrant
- [x] Save document metadata in MongoDB

### 2. Conversational RAG API (`POST /chat`)
- [x] Custom RAG, without `RetrievalQAChain`
- [x] Chat memory in Redis
- [x] Multi-turn queries
- [x] Interview booking (name, email, date, time) using an LLM
- [x] Booking information stored in MongoDB

## Setup
Requires Python 3.10+, plus Qdrant Cloud, Redis Cloud, MongoDB Atlas and Groq accounts.

    python -m venv venv
    venv\Scripts\activate          # Linux/macOS: source venv/bin/activate
    pip install -r requirements.txt
    copy .env.example .env         # Linux/macOS: cp; then fill in your values
    uvicorn app.main:app --reload

API docs: http://localhost:8000/docs

## How it works
- **Ingestion:** file → text → chunks → embeddings → Qdrant, with metadata in MongoDB.
- **Chunking:** `fixed` splits by character count with overlap. `recursive` splits by paragraphs, lines, sentences, then words.
- **Chat:** history is read from Redis, follow-ups are rewritten, relevant chunks are retrieved and the LLM answers.
- **Booking:** the LLM extracts the details, Pydantic validates them and MongoDB stores them.

## Screenshots

### Document upload
**Fixed chunking**

![Upload fixed](screenshots/upload-fixed.png)

**Recursive chunking**

![Upload recursive](screenshots/upload-recursive.png)

### Vectors in Qdrant
**Fixed chunking**

![Qdrant fixed](screenshots/qdrant-fixed.png)

**Recursive chunking**

![Qdrant recursive](screenshots/qdrant-recursive.png)

### Metadata in MongoDB
![Metadata](screenshots/metadata.png)

### Multi-turn chat
![Chat](screenshots/chat.png)

### Chat memory in Redis
![Redis](screenshots/redis.png)

### Interview booking
![Booking request](screenshots/booking.png)
![Stored booking](screenshots/booking-db.png)

## Limitations
No authentication, automated tests or OCR for scanned PDFs.