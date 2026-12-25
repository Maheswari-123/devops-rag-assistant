# DevOps RAG Assistant

An AI-powered DevOps troubleshooting assistant built using **Retrieval-Augmented Generation (RAG)**.

This application answers DevOps-related questions using technical troubleshooting documentation (runbooks). It retrieves relevant information using semantic similarity search and generates context-based answers using Google Gemini.

The application exposes REST API endpoints using FastAPI, allowing users to interact with the RAG pipeline.

## Features

- Document ingestion from Markdown troubleshooting runbooks.
- Text splitting and semantic embeddings using Sentence Transformers.
- Vector storage and similarity search using ChromaDB.
- Context-based answer generation using Google Gemini.
- REST API endpoints using FastAPI.
- Docker containerization.
- Automated CI pipeline using GitHub Actions.
- Docker image vulnerability scanning using Trivy.
- Docker image publishing to GitHub Container Registry (GHCR).
- Kubernetes deployment using K3d/K3s in GitHub Codespaces.

## Architecture

### Document Ingestion Flow

1. Load DevOps troubleshooting documents from the `docs/` directory.
2. Split documents into smaller chunks using `RecursiveCharacterTextSplitter`.
3. Generate vector embeddings using `sentence-transformers/all-MiniLM-L6-v2`.
4. Store the embeddings and document chunks in ChromaDB.

### Question and Answer Flow

1. A user submits a DevOps question through the `/ask` API endpoint.
2. The question is converted into a vector embedding.
3. ChromaDB performs similarity search and retrieves the top 3 relevant document chunks.
4. The retrieved context is passed to Google Gemini.
5. Gemini generates an answer based on the retrieved documentation.
6. The API returns the generated answer along with the source document names.

The application is designed to use the available documentation as its knowledge source and indicate when the retrieved information is insufficient.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM Framework | LangChain |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| LLM | Google Gemini |
| API Framework | FastAPI |
| API Server | Uvicorn |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Image Vulnerability Scanning | Trivy |
| Container Registry | GitHub Container Registry (GHCR) |
| Container Orchestration | Kubernetes |
| Kubernetes Environment | K3d / K3s |
| Development Environment | GitHub Codespaces |

## Troubleshooting Runbooks

The application currently uses the following Markdown documents as its knowledge base:

- `CrashLoopBackOff.md` – Troubleshooting Kubernetes pods in CrashLoopBackOff state.
- `ImagePullBackOff.md` – Diagnosing container image pull failures.
- `EKS-Networking.md` – AWS EKS networking troubleshooting.
- `Jenkins-Pipeline-Failures.md` – Common Jenkins pipeline failure scenarios.
- `Terraform-State-Lock.md` – Troubleshooting Terraform state locking issues.

## Project Setup

### Prerequisites

- Python 3.12
- Git
- Google Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/Maheswari-123/devops-rag-assistant.git

cd devops-rag-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Keep the `.env` file private. Do not commit API keys or other secrets to GitHub.

### 5. Ingest Documents

Run the ingestion script to process the troubleshooting runbooks and generate the ChromaDB vector database.

```bash
python ingest.py
```

### 6. Start the FastAPI Application

```bash
uvicorn app:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

FastAPI interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks whether the API is responding. |
| POST | `/ask` | Accepts a DevOps question and returns an answer with source documents. |

### Health Check

**Request:**

```http
GET /health
```

**Response:**

```json
{
  "status": "healthy"
}
```

### Ask a Question

**Request:**

```http
POST /ask
Content-Type: application/json
```

**Request Body:**

```json
{
  "question": "How do I troubleshoot a Kubernetes pod in CrashLoopBackOff?"
}
```

**Example Response:**

```json
{
  "answer": "To troubleshoot a Kubernetes pod in CrashLoopBackOff, follow these steps:\n\n1. Check the pod status using kubectl get pods.\n2. Describe the pod using kubectl describe pod.\n3. Check container logs using kubectl logs.\n4. If the container has restarted, check previous logs using kubectl logs --previous.",
  "sources": [
    "docs/CrashLoopBackOff.md"
  ]
}
```

## Docker

The application is containerized using Docker.

The Dockerfile:

- Uses Python 3.12 slim as the base image.
- Installs CPU-only PyTorch.
- Installs application dependencies.
- Generates the ChromaDB vector database during image build.
- Configures the Hugging Face model cache.
- Runs the application using a non-root user.
- Exposes port 8000.

Build the Docker image:

```bash
docker build -t devops-rag-assistant .
```

Run the container:

```bash
docker run -d \
  -p 8000:8000 \
  -e GOOGLE_API_KEY=your_google_gemini_api_key \
  --name rag-assistant \
  devops-rag-assistant
```

## CI/CD Pipeline

GitHub Actions is used to automate the Docker image build, vulnerability scanning, health endpoint testing, and image publishing.

### Pipeline Workflow

1. **Checkout:** Checks out the source code from the GitHub repository.
2. **Docker Build:** Builds the Docker image using the Dockerfile.
3. **Security Scan:** Scans the Docker image using Trivy for CRITICAL and HIGH vulnerabilities.
4. **Container Health Test:** Starts the container and validates the `/health` endpoint.
5. **Registry Authentication:** Authenticates with GitHub Container Registry using `GITHUB_TOKEN`.
6. **Image Publishing:** Tags and pushes the Docker image to GHCR.

The pipeline runs on pushes and pull requests targeting the `main` branch. Image publishing is performed only on pushes.

### Container Registry

The Docker image is published to GitHub Container Registry.

**Image:**

```text
ghcr.io/maheswari-123/devops-rag-assistant:latest
```

**Pull the image:**

```bash
docker pull ghcr.io/maheswari-123/devops-rag-assistant:latest
```

**GHCR Package:**

[View Docker Image on GitHub Container Registry](https://github.com/users/Maheswari-123/packages/container/package/devops-rag-assistant)

## Kubernetes Deployment

The application is deployed on a local Kubernetes cluster created using **K3d (K3s)** inside GitHub Codespaces.

### Kubernetes Resources

- **Deployment:** Manages the application pod and container configuration.
- **Service:** Exposes the application internally using a ClusterIP service.
- **Secret:** Stores the Google Gemini API key and injects it into the application container.
- **Probes:** Startup, liveness, and readiness probes use the `/health` endpoint.
- **Resource Management:** CPU and memory requests and limits are configured for the application container.

### Deployment Commands

Create the Kubernetes Secret:

```bash
kubectl create secret generic rag-assistant-secret \
  --from-literal=GOOGLE_API_KEY="$GOOGLE_API_KEY"
```

Apply the Kubernetes Deployment and Service:

```bash
kubectl apply -f k8s/deployment.yaml

kubectl apply -f k8s/service.yaml
```

Verify the deployment:

```bash
kubectl get pods

kubectl get deployments

kubectl get services
```

Access the application using port forwarding:

```bash
kubectl port-forward svc/rag-assistant-service 8000:8000
```

The API can then be accessed at:

```text
http://localhost:8000/docs
```

**Note:** Kubernetes deployment was implemented and tested using K3d/K3s in GitHub Codespaces. AWS EKS deployment is a planned enhancement.

## Screenshots

### Kubernetes Deployment

![Kubernetes Deployment](screenshots/kubernetes-deployment.webp)

### RAG API Response

![RAG API Response](screenshots/rag-api-response.webp)

## Security Practices

- API keys are managed through environment variables.
- `.env` files are excluded using `.gitignore` and `.dockerignore`.
- Kubernetes Secret is used to provide the Gemini API key to the application.
- The application container runs as a non-root user.
- Trivy scans Docker images for known vulnerabilities.
- Docker images are published to GitHub Container Registry.

## Project Structure

```text
devops-rag-assistant/
│
├── docs/
│   ├── CrashLoopBackOff.md
│   ├── ImagePullBackOff.md
│   ├── EKS-Networking.md
│   ├── Jenkins-Pipeline-Failures.md
│   └── Terraform-State-Lock.md
│
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
│
├── screenshots/
│   ├── kubernetes-deployment.webp
│   └── rag-api-response.webp
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app.py
├── ingest.py
├── query.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## Future Enhancements

- Deploy the application on AWS EKS.
- Integrate Argo CD for GitOps-based continuous deployment.
- Add Prometheus and Grafana monitoring.
- Implement automated integration and retrieval tests.
- Improve application error handling and logging.
- Expand the troubleshooting knowledge base with additional DevOps runbooks.

## Author

**Uma Maheswari**

DevOps / CloudOps Engineer

[GitHub Repository](https://github.com/Maheswari-123/devops-rag-assistant)