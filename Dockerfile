
FROM python:3.12-slim

WORKDIR /app

# Install CPU-only PyTorch
RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Upgrade vulnerable Python dependencies
RUN pip install --no-cache-dir --force-reinstall setuptools==78.1.1 wheel==0.46.2 jaraco.context==6.1.0

COPY . .

# Store the embedding model cache inside the application directory
ENV HF_HOME=/app/.cache/huggingface

# Generate ChromaDB during image build
RUN python ingest.py

# Run application as a non-root user
RUN useradd -m appuser && chown -R appuser:appuser /app

USER appuser

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]