---
name: 'create-deployment-workflow'
description: 'Generate GitHub Actions CI/CD workflow'
argument-hint: '[environment] [platform]'
tools: ['createFile']
---

Generate a GitHub Actions CI/CD workflow for deploying to **${input:environment:staging}** on **${input:platform:AWS}**.

Create `.github/workflows/deploy-${input:environment}.yml` with:

## Workflow Structure

### 1. Trigger Configuration
```yaml
name: Deploy to ${input:environment}

on:
  push:
    branches:
      - ${input:environment == "production" ? "main" : input:environment}
  workflow_dispatch:  # Manual trigger
```

### 2. Environment Variables and Secrets
```yaml
env:
  PYTHON_VERSION: '3.11'
  NODE_VERSION: '18'
  ENVIRONMENT: ${input:environment}

jobs:
  deploy:
    runs-on: ubuntu-latest
    environment: ${input:environment}
    
    steps:
      # Steps here
```

### 3. Standard Steps

#### Checkout Code
```yaml
- name: Checkout code
  uses: actions/checkout@v4
```

#### Setup Languages
```yaml
- name: Set up Python
  uses: actions/setup-python@v5
  with:
    python-version: ${{ env.PYTHON_VERSION }}
    cache: 'pip'

- name: Set up Node.js
  uses: actions/setup-node@v4
  with:
    node-version: ${{ env.NODE_VERSION }}
    cache: 'npm'
```

#### Install Dependencies
```yaml
- name: Install Python dependencies
  run: |
    python -m pip install --upgrade pip
    pip install -r requirements.txt

- name: Install Node dependencies
  run: npm ci
```

#### Run Tests
```yaml
- name: Run tests
  run: |
    pytest tests/ --cov=src --cov-report=xml
    
- name: Upload coverage
  uses: codecov/codecov-action@v3
  with:
    files: ./coverage.xml
```

#### Run Linting
```yaml
- name: Lint with flake8
  run: |
    pip install flake8
    flake8 src/ --count --max-line-length=100 --statistics

- name: Check formatting with Black
  run: |
    pip install black
    black --check src/

- name: Type check with mypy
  run: |
    pip install mypy
    mypy src/
```

#### Security Scanning
```yaml
- name: Security scan with Bandit
  run: |
    pip install bandit
    bandit -r src/ -f json -o bandit-report.json
    
- name: Dependency check
  run: |
    pip install safety
    safety check
```

## Platform-Specific Deployment

### AWS Deployment
```yaml
- name: Configure AWS credentials
  uses: aws-actions/configure-aws-credentials@v4
  with:
    aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
    aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
    aws-region: us-east-1

- name: Deploy to AWS Lambda
  run: |
    pip install awscli
    sam build
    sam deploy \
      --stack-name myapp-${input:environment} \
      --s3-bucket deployment-bucket \
      --capabilities CAPABILITY_IAM \
      --parameter-overrides Environment=${input:environment}

- name: Run smoke tests
  run: |
    python scripts/smoke_tests.py --env ${input:environment}
```

### Azure Deployment
```yaml
- name: Azure Login
  uses: azure/login@v1
  with:
    creds: ${{ secrets.AZURE_CREDENTIALS }}

- name: Deploy to Azure
  uses: azure/webapps-deploy@v2
  with:
    app-name: myapp-${input:environment}
    package: .
```

### Docker/Kubernetes Deployment
```yaml
- name: Build Docker image
  run: |
    docker build -t myapp:${input:environment} .
    
- name: Push to registry
  run: |
    echo ${{ secrets.DOCKER_PASSWORD }} | docker login -u ${{ secrets.DOCKER_USERNAME }} --password-stdin
    docker tag myapp:${input:environment} myregistry/myapp:${input:environment}
    docker push myregistry/myapp:${input:environment}

- name: Deploy to Kubernetes
  run: |
    kubectl config use-context ${input:environment}
    kubectl set image deployment/myapp myapp=myregistry/myapp:${input:environment}
    kubectl rollout status deployment/myapp
```

## Complete Workflow Example

```yaml
name: Deploy to ${input:environment}

on:
  push:
    branches:
      - ${input:environment}
  workflow_dispatch:

env:
  PYTHON_VERSION: '3.11'
  ENVIRONMENT: ${input:environment}

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ env.PYTHON_VERSION }}
          cache: 'pip'
      
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install -r requirements-dev.txt
      
      - name: Run tests
        run: pytest tests/ --cov=src --cov-report=xml
      
      - name: Lint
        run: |
          flake8 src/
          black --check src/
          mypy src/
      
      - name: Security scan
        run: |
          bandit -r src/
          safety check

  deploy:
    needs: test
    runs-on: ubuntu-latest
    environment: ${input:environment}
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v4
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: us-east-1
      
      - name: Deploy
        run: |
          sam build
          sam deploy --stack-name myapp-${input:environment} --no-confirm-changeset
      
      - name: Smoke tests
        run: python scripts/smoke_tests.py --env ${input:environment}
      
      - name: Notify on success
        if: success()
        run: |
          echo "Deployment to ${input:environment} successful"
      
      - name: Notify on failure
        if: failure()
        run: |
          echo "Deployment to ${input:environment} failed"
```

## Required Secrets

Configure these in GitHub repository settings:
- `AWS_ACCESS_KEY_ID` - AWS access key
- `AWS_SECRET_ACCESS_KEY` - AWS secret key
- `DOCKER_USERNAME` - Docker registry username
- `DOCKER_PASSWORD` - Docker registry password

## Environment Configuration

Create environment in GitHub:
1. Go to Settings → Environments
2. Create `${input:environment}` environment
3. Add protection rules if needed
4. Configure environment secrets

## Final Checklist
- [ ] Workflow triggers configured
- [ ] Test job with linting and coverage
- [ ] Security scanning included
- [ ] Platform-specific deployment steps
- [ ] Smoke tests after deployment
- [ ] Notification on success/failure
- [ ] Required secrets documented
- [ ] Environment configured in GitHub
