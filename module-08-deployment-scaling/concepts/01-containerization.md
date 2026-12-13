# Containerization

> Module 08: Deployment and Scaling — exam weight 5%.

### 1.1 Dockerfile for Agent

```dockerfile
# Dockerfile
FROM nvcr.io/nvidia/pytorch:24.01-py3

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 8000

# Run application
CMD ["python", "agent_server.py"]
```

### 1.2 Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  agent:
    build: .
    ports:
      - "8000:8000"
    environment:
      - NVIDIA_API_KEY=${NVIDIA_API_KEY}
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: all
              capabilities: [gpu]
  
  vectordb:
    image: milvusdb/milvus:latest
    ports:
      - "19530:19530"
  
  redis:
    image: redis:latest
    ports:
      - "6379:6379"
```

> 📝 **EXAM TIP**
> 
> Containerization ensures consistency across environments. Use multi-stage builds to reduce image size.

---
