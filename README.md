# DevOps RAG Assistant

An AI-powered DevOps troubleshooting assistant built using Retrieval-Augmented Generation (RAG).

This application answers DevOps-related questions using technical troubleshooting documentation (runbooks).

It retrieves relevant information from the documentation using semantic similarity search and generates answers using Google Gemini.

The application exposes REST API endpoints using FastAPI so users can interact with the RAG pipeline.

## Architecture

### Document Ingestion Flow

1. Load DevOps troubleshooting documents from the `docs/` directory.
2. Split documents into smaller chunks using RecursiveCharacterTextSplitter.
3. Generate embeddings using the Sentence Transformers model.
4. Store the embeddings and document chunks in ChromaDB.

### Question Answering Flow

1. User submits a DevOps troubleshooting question.
2. FastAPI receives the question through the `/ask` endpoint.
3. The embedding model converts the question into a vector representation.
4. ChromaDB retrieves the three most relevant document chunks using similarity search.
5. Retrieved context is passed to Google Gemini.
6. Gemini generates an answer based only on the retrieved context.
7. FastAPI returns the answer along with source document filenames.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| LangChain | Connects RAG components |
| Sentence Transformers | Generates document and query embeddings |
| ChromaDB | Stores and retrieves vector embeddings |
| Google Gemini | Generates answers using retrieved context |
| FastAPI | Exposes REST API endpoints |
| Uvicorn | Runs the FastAPI application |
| Docker | Containerization configuration |

## Local Setup and Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Maheswari-123/devops-rag-assistant.git
cd devops-rag-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Google Gemini API Key

Create a `.env` file in the project root directory:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

### 5. Ingest Documents

```bash
python ingest.py
```

This loads the troubleshooting documents, generates embeddings, and stores them in ChromaDB.

### 6. Start the FastAPI Application

```bash
uvicorn app:app --reload
```

### 7. Access the API

- Health Check: http://127.0.0.1:8000/health
- API Documentation: http://127.0.0.1:8000/docs

Use the interactive Swagger UI to submit DevOps troubleshooting questions.

## API Endpoints

### 1. Health Check

**Method:** `GET`

**Endpoint:** `/health`

Checks whether the FastAPI application is running.

**Response:**

```json
{
  "status": "healthy"
}
```

### 2. Ask a DevOps Question

**Method:** `POST`

**Endpoint:** `/ask`

Accepts a DevOps troubleshooting question and returns an answer with source document filenames.

**Request:**

```json
{
  "question": "Why is my Kubernetes pod in CrashLoopBackOff?"
}
```

**Response:**

```json
{
  "answer": "Based on the provided documentation, common causes include application errors, incorrect configuration, missing environment variables, and liveness probe failures.",
  "sources": [
    "docs\\CrashLoopBackOff.md"
  ]
}
```