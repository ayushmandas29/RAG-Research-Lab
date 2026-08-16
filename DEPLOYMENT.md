# Enterprise RAG Deployment Guide

## 1. Local Development Execution
```bash
# Install dependencies
pip install -r requirements.txt

# Run FastAPI development server with auto-reload
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

## 2. Docker Compose Deployment
```bash
# Build and launch RAG API, Qdrant Vector DB, Redis Cache, and Prometheus
docker-compose -f docker/docker-compose.yml up --build -d

# Verify system health
curl http://localhost:8000/api/v1/health
```

## 3. Kubernetes Production Deployment
```bash
# Create namespace
kubectl create namespace rag-system

# Apply secrets and configmaps
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secret.yaml

# Deploy service, pods, HPA, and Ingress
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/hpa.yaml
kubectl apply -f k8s/ingress.yaml
```
