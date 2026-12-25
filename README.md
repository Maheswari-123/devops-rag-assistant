# DevOps RAG Assistant

An AI-powered DevOps troubleshooting assistant built using **Retrieval-Augmented Generation (RAG)**.

The application retrieves relevant information from DevOps troubleshooting runbooks using semantic search and generates context-based answers using Google Gemini. It exposes REST APIs through FastAPI and is containerized and deployed on Kubernetes.

## Architecture

### Application Flow

1. User submits a DevOps troubleshooting question through the REST API.
2. The application converts the question into embeddings.
3. ChromaDB performs semantic similarity search against indexed runbooks.
4. Relevant documentation is retrieved.
5. Google Gemini generates an answer using the retrieved context.
6. The API returns the answer along with source document filenames.

### CI/CD and Deployment Flow

1. Code is pushed to GitHub.
2. GitHub Actions triggers the CI pipeline.
3. Docker image is built.
4. Trivy scans the image for vulnerabilities.
5. Container health endpoint is tested.
6. The Docker image is pushed to GitHub Container Registry (GHCR).
7. Kubernetes pulls the image and deploys the application.

## Technology Stack

| Category | Technologies |
|---|---|
| Language | Python |
| AI / LLM | Google Gemini |
| RAG Framework | LangChain |
| Embeddings | Hugging Face Sentence Transformers |
| Vector Database | ChromaDB |
| API | FastAPI |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Security Scanning | Trivy |
| Container Registry | GitHub Container Registry |
| Orchestration | Kubernetes (K3s using K3d) |

## Project Features

- Semantic search across DevOps troubleshooting documentation.
- Context-based answer generation using Google Gemini.
- Source document identification in API responses.
- REST API endpoints using FastAPI.
- Docker containerization with a non-root application user.
- Automated Docker build and vulnerability scanning using GitHub Actions.
- Container image publishing to GHCR.
- Kubernetes Deployment and ClusterIP Service.
- Kubernetes startup, liveness and readiness probes.
- Kubernetes Secret for Gemini API key management.

## Troubleshooting Documentation

The application currently uses the following Markdown runbooks:

- CrashLoopBackOff
- ImagePullBackOff
- EKS Networking
- Jenkins Pipeline Failures
- Terraform State Lock

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Application health check |
| POST | `/ask` | Ask a DevOps troubleshooting question |
| GET | `/docs` | Interactive Swagger API documentation |

### Example API Request

`POST /ask`

```json
{
  "question": "How do I troubleshoot a Kubernetes pod in CrashLoopBackOff?"
}
```

### Example Response

```json
{
  "answer": "To troubleshoot a Kubernetes pod in CrashLoopBackOff, check the pod status, describe the pod and inspect container logs...",
  "sources": [
    "docs/CrashLoopBackOff.md"
  ]
}
```

## CI/CD Pipeline

GitHub Actions automates the following stages:

- Source code checkout.
- Docker image build.
- Trivy vulnerability scanning.
- Container health endpoint testing.
- Authentication to GitHub Container Registry.
- Docker image publishing with `latest` and commit SHA tags.

## Kubernetes Deployment

The application was successfully deployed and tested on a local Kubernetes cluster created using K3d in GitHub Codespaces.

Kubernetes resources:

- Deployment
- ClusterIP Service
- Secret
- Startup Probe
- Liveness Probe
- Readiness Probe
- CPU and memory requests and limits

### Deployment Verification

The following validations were completed successfully:

- Kubernetes node reached `Ready` status.
- Application container reached `Running` and `Ready`.
- Kubernetes Service exposed the application on port `8000`.
- `/health` endpoint returned HTTP 200.
- `/ask` endpoint successfully generated a troubleshooting response with the relevant source document.

**Note:** This project was deployed on K3s using K3d for Kubernetes practice. It was not deployed to AWS EKS.

## Security Practices

- Gemini API key stored outside source code.
- `.env` and Kubernetes secret manifest excluded from Git.
- Kubernetes Secret used to inject the API key into the container.
- Docker container runs as a non-root user.
- Trivy used to scan container images for HIGH and CRITICAL vulnerabilities.

## Repository Structure

```text
devops-rag-assistant/
│
├── docs/
│   ├── CrashLoopBackOff.md
│   ├── EKS-Networking.md
│   ├── ImagePullBackOff.md
│   ├── Jenkins-Pipeline-Failures.md
│   └── Terraform-State-Lock.md
│
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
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

- Deploy the application to AWS EKS.
- Implement monitoring using Prometheus and Grafana.
- Add automated integration tests.
- Improve API error handling and dependency health checks.
- Implement GitOps-based deployment using Argo CD.

## Author

**DevOps / CloudOps Engineer**

[GitHub Repository](https://github.com/Maheswari-123/devops-rag-assistant)