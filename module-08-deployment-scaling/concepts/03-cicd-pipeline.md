# CI/CD Pipeline

> Module 08: Deployment and Scaling — exam weight 5%.

### 3.1 GitHub Actions Workflow

```yaml
# .github/workflows/deploy.yml
name: Deploy Agent

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run tests
        run: |
          pip install -r requirements.txt
          pytest tests/
  
  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Build Docker image
        run: |
          docker build -t myregistry/agent:${{ github.sha }} .
          docker push myregistry/agent:${{ github.sha }}
  
  deploy:
    needs: build
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to Kubernetes
        run: |
          kubectl set image deployment/agent-deployment \
            agent=myregistry/agent:${{ github.sha }}
          kubectl rollout status deployment/agent-deployment
```

> 📝 **EXAM TIP**
> 
> CI/CD automates testing, building, and deployment. Always test before deploying to production.

---
