# ☸️ Kubernetes Deployment — Production Grade

Production-ready Kubernetes deployment with Liveness/Readiness Probes, ConfigMaps, Resource Limits, and Nginx Ingress.

---

## 🏗️ Architecture

| Layer | Component | Details |
|-------|-----------|---------|
| External Traffic | Nginx Ingress | Domain based routing |
| Internal Routing | ClusterIP Service | Port 80 → 5000 |
| Application | Flask + Gunicorn | 2 Replica Pods |
| Config | ConfigMap | Environment variables |

---

## ✅ Features

- 2 replica pods — high availability
- Liveness probe — auto restart if app crashes
- Readiness probe — no traffic until app is ready
- ConfigMap — environment variables separate from code
- Resource limits — CPU and memory controlled
- Nginx Ingress — domain based routing

---

## 📁 Project Structure

```
k8s-deployment/
├── app/
│   ├── app.py              # Flask application
│   ├── requirements.txt    # Dependencies
│   └── Dockerfile          # Multi-stage build
├── k8s/
│   └── base/
│       ├── configmap.yaml  # Environment variables
│       ├── deployment.yaml # App deployment + probes
│       ├── service.yaml    # ClusterIP service
│       └── ingress.yaml    # Nginx ingress routing
└── README.md
```

---

## 🚀 Deploy on Kubernetes

```bash
# Apply all manifests
kubectl apply -f k8s/base/configmap.yaml
kubectl apply -f k8s/base/deployment.yaml
kubectl apply -f k8s/base/service.yaml
kubectl apply -f k8s/base/ingress.yaml

# Check status
kubectl get pods
kubectl get service
kubectl get ingress
```

---

## 📡 API Endpoints

| Endpoint | Purpose |
|----------|---------|
| `/` | Welcome message |
| `/health` | Liveness probe |
| `/ready` | Readiness probe |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Kubernetes | Container orchestration |
| Flask + Gunicorn | Web application |
| Docker | Containerization |
| Nginx Ingress | External traffic routing |
| ConfigMap | Environment configuration |