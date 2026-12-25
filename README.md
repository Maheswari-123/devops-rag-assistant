# DevOps RAG Assistant

An AI-powered DevOps troubleshooting assistant built using Retrieval-Augmented Generation (RAG).

This application answers DevOps-related troubleshooting questions using technical documentation (runbooks). It retrieves relevant information from the documentation using semantic similarity search and generates context-aware answers using Google Gemini.

The application exposes REST API endpoints using FastAPI so users can interact with the RAG pipeline.

## Architecture

### Document Ingestion Flow

1. Load DevOps troubleshooting documents from the `docs/` directory.
2. Split documents into smaller chunks using Recursive Character Text Splitter.
3. Generate embeddings using the Sentence Transformers model.
4. Store document embeddings in ChromaDB.

### Query Processing Flow

1. User submits a troubleshooting question through the FastAPI endpoint.
2. The question is converted into embeddings.
3. ChromaDB retrieves the most relevant document chunks.
4. Retrieved context is passed to Google Gemini.
5. Gemini generates an answer based on the retrieved documentation.
6. The API returns the generated answer along with source document filenames.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| AI / LLM | Google Gemini |
| RAG Framework | LangChain |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| API Framework | FastAPI |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Container Registry | GitHub Container Registry (GHCR) |
| Image Security | Trivy |
| Container Orchestration | Kubernetes (K3s / K3d) |
| Development Environment | GitHub Codespaces |

## Project Features

- Document ingestion from Markdown runbooks.
- Text chunking and semantic embedding generation.
- Vector-based similarity search using ChromaDB.
- Context-aware responses using Google Gemini.
- Source document references in API responses.
- REST API endpoints using FastAPI.
- Docker-based application packaging.
- Automated CI/CD pipeline using GitHub Actions.
- Container vulnerability scanning using Trivy.
- Docker image publishing to GitHub Container Registry.
- Kubernetes deployment with health probes and resource limits.
- Kubernetes Secret for API key management.

## Troubleshooting Documentation

The application currently uses the following DevOps troubleshooting runbooks:

- CrashLoopBackOff
- ImagePullBackOff
- EKS Networking
- Jenkins Pipeline Failures
- Terraform State Lock

## Application API

The application provides the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Application health check |
| POST | `/ask` | Submit a DevOps troubleshooting question |
| GET | `/docs` | Interactive Swagger API documentation |

### Example API Request

```json
{
  "question": "How do I troubleshoot a Kubernetes pod in CrashLoopBackOff?"
}
```

### Example API Response

```json
{
  "answer": "To troubleshoot a Kubernetes pod in CrashLoopBackOff, follow these steps: check the pod status, describe the pod, and inspect the container logs.",
  "sources": [
    "docs/CrashLoopBackOff.md"
  ]
}
```

## CI/CD Pipeline

GitHub Actions automates the Docker image build, security scanning, container health validation, and image publishing process.

### Pipeline Workflow

1. Trigger the workflow on pushes and pull requests to the `main` branch.
2. Checkout the source code.
3. Build the Docker image.
4. Scan the Docker image for vulnerabilities using Trivy.
5. Run the container and validate its health endpoint.
6. Authenticate with GitHub Container Registry.
7. Push the Docker image to GHCR with Git commit SHA and `latest` tags.

### Published Docker Image

[View Docker Image on GitHub Container Registry](https://github.com/users/Maheswari-123/packages/container/package/devops-rag-assistant)

Pull the published image:

```bash
docker pull ghcr.io/maheswari-123/devops-rag-assistant:latest
```

## Kubernetes Deployment

The application is deployed on a local K3s cluster created using K3d inside GitHub Codespaces.

### Kubernetes Resources

- Deployment: Manages the application pod.
- Service: Exposes the application internally using ClusterIP.
- Secret: Stores the Google Gemini API key.
- Startup Probe: Checks application startup.
- Liveness Probe: Monitors application health.
- Readiness Probe: Checks whether the application is ready to receive traffic.
- Resource Requests and Limits: Define CPU and memory requirements.

### Deployment Commands

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml

kubectl get nodes
kubectl get pods
kubectl get services
```

### Kubernetes Deployment Verification

The following screenshot shows the Kubernetes node, application pod, and service status.

![Kubernetes Deployment](screenshots/kubernetes-deployment.webp)

### RAG API Response

The following screenshot demonstrates a successful troubleshooting query through the FastAPI endpoint, including the generated answer and source document reference.

![RAG API Response](screenshots/rag-api-response.webp)

Note: Kubernetes deployment was performed using K3s/K3d in GitHub Codespaces. AWS EKS deployment is a planned enhancement.

## Security Practices

- API keys are stored using environment variables and Kubernetes Secrets.
- `.env` and Kubernetes Secret manifests containing sensitive values are excluded from Git.
- Docker image vulnerabilities are scanned using Trivy.
- The application container runs as a non-root user.
- CPU and memory requests and limits are configured for the Kubernetes workload.

## Project Structure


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


## Future Enhancements

- Deploy the application on AWS EKS.
- Integrate Prometheus and Grafana for monitoring.
- Implement automated integration testing.
- Improve API error handling and logging.
- Integrate Argo CD for GitOps-based deployment.

## Author

Uma Maheswari

DevOps / CloudOps Engineer

GitHub: [Maheswari-123](https://github.com/Maheswari-123)

Project Repository: [devops-rag-assistant](https://github.com/Maheswari-123/devops-rag-assistant)