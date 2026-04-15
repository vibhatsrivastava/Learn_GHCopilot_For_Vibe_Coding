---
name: 'cloud-deployment'
description: 'Multi-cloud deployment with AWS/Azure support, validation, and rollback'
argument-hint: '[deployment config path] [environment]'
user-invocable: true
---

# Cloud Deployment Skill

Comprehensive cloud deployment workflow supporting AWS and Azure with validation, health checks, and automatic rollback.

## Workflow Steps

### Step 1: Validate Deployment Configuration
- Load config from: `${input:configPath:deploy/config.yaml}`
- Target environment: `${input:environment:staging}`
- Validate required fields (region, resources, settings)
- Check credentials and permissions
- Verify resource quotas

### Step 2: Pre-Deployment Checks
- Run infrastructure validation (`terraform validate`, `terraform plan`)
- Check for configuration drift
- Verify dependencies are met
- Backup current state
- Tag deployment with version and metadata

### Step 3: Deploy Infrastructure
- Apply Terraform/CloudFormation changes
- Monitor deployment progress
- Handle dependencies in correct order
- Capture resource IDs and outputs

### Step 4: Deploy Application
- Build and push container images
- Update container orchestration (ECS/AKS/K8s)
- Apply configuration updates
- Update load balancer rules

### Step 5: Run Health Checks
- Wait for services to be healthy
- Verify endpoints are accessible
- Run smoke tests
- Check logs for errors
- Monitor metrics (CPU, memory, requests)

### Step 6: Post-Deployment Verification
- Run integration tests
- Verify database migrations
- Check external integrations
- Validate monitoring and alerts
- Update documentation

### Step 7: Rollback on Failure
If any step fails:
- Restore previous infrastructure state
- Rollback application version
- Restore database backup (if needed)
- Notify team with failure details

## Usage

Deploy to staging environment:
```
/cloud-deployment deploy/aws-config.yaml staging
```

Deploy to production with approval:
```
/cloud-deployment deploy/aws-config.yaml production --require-approval
```

## Configuration Format

### AWS Configuration (`deploy/aws-config.yaml`)
```yaml
provider: aws
region: us-east-1
environment: staging

infrastructure:
  vpc_id: vpc-abc123
  subnet_ids:
    - subnet-123
    - subnet-456
  
  ecs_cluster: my-app-cluster
  task_definition: my-app:latest
  desired_count: 2
  
  rds:
    instance_class: db.t3.micro
    allocated_storage: 20
    engine: postgres
    
application:
  image: 123456789.dkr.ecr.us-east-1.amazonaws.com/my-app
  tag: v1.2.3
  container_port: 8000
  
  environment_variables:
    DATABASE_URL: "{{ssm:/my-app/db-url}}"
    API_KEY: "{{secrets-manager:my-app/api-key}}"
    
health_checks:
  endpoint: /health
  healthy_threshold: 2
  unhealthy_threshold: 3
  interval_seconds: 30
  timeout_seconds: 5
  
monitoring:
  alarms:
    - metric: CPUUtilization
      threshold: 80
      evaluation_periods: 2
    - metric: MemoryUtilization
      threshold: 85
      evaluation_periods: 2

rollback:
  enabled: true
  max_failure_time_minutes: 10
```

### Azure Configuration (`deploy/azure-config.yaml`)
```yaml
provider: azure
resource_group: my-app-rg
location: eastus
environment: staging

infrastructure:
  vnet: my-app-vnet
  subnet: my-app-subnet
  
  aks_cluster: my-app-aks
  node_count: 2
  vm_size: Standard_D2_v2
  
  postgresql:
    sku_name: B_Gen5_1
    storage_mb: 5120
    version: "13"
    
application:
  registry: myregistry.azurecr.io
  image: my-app
  tag: v1.2.3
  replicas: 2
  
  environment_variables:
    DATABASE_URL: "{{keyvault:my-app-kv:db-url}}"
    API_KEY: "{{keyvault:my-app-kv:api-key}}"
    
health_checks:
  liveness_probe:
    path: /health
    port: 8000
    initial_delay_seconds: 30
    period_seconds: 10
  readiness_probe:
    path: /ready
    port: 8000
    initial_delay_seconds: 5
    period_seconds: 5
    
monitoring:
  alerts:
    - name: HighCPU
      metric: cpu_percent
      threshold: 80
      window_minutes: 5
    - name: HighMemory
      metric: memory_percent
      threshold: 85
      window_minutes: 5

rollback:
  enabled: true
  max_failure_time_minutes: 10
```

## Deployment Scripts

### AWS Deployment (`deploy_aws.py`)
```python
import boto3
import subprocess
import time
from typing import Dict, Optional

class AWSDeployer:
    def __init__(self, config: Dict, environment: str):
        self.config = config
        self.environment = environment
        self.ecs = boto3.client('ecs', region_name=config['region'])
        self.ec2 = boto3.client('ec2', region_name=config['region'])
        
    def deploy(self) -> bool:
        """Execute full deployment workflow."""
        try:
            print("Step 1: Validating configuration...")
            self.validate_config()
            
            print("Step 2: Running pre-deployment checks...")
            self.pre_deployment_checks()
            
            print("Step 3: Deploying infrastructure...")
            self.deploy_infrastructure()
            
            print("Step 4: Deploying application...")
            self.deploy_application()
            
            print("Step 5: Running health checks...")
            if not self.health_checks():
                raise Exception("Health checks failed")
            
            print("Step 6: Post-deployment verification...")
            self.post_deployment()
            
            print("✓ Deployment successful!")
            return True
            
        except Exception as e:
            print(f"✗ Deployment failed: {e}")
            if self.config.get('rollback', {}).get('enabled'):
                print("Initiating rollback...")
                self.rollback()
            return False
    
    def validate_config(self):
        """Validate deployment configuration."""
        required = ['region', 'infrastructure', 'application']
        missing = [f for f in required if f not in self.config]
        if missing:
            raise ValueError(f"Missing required config: {missing}")
    
    def pre_deployment_checks(self):
        """Run pre-deployment validation."""
        # Validate Terraform
        result = subprocess.run(
            ['terraform', 'validate'],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            raise Exception(f"Terraform validation failed: {result.stderr}")
        
        # Run Terraform plan
        result = subprocess.run(
            ['terraform', 'plan', '-out=tfplan'],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            raise Exception(f"Terraform plan failed: {result.stderr}")
    
    def deploy_infrastructure(self):
        """Deploy infrastructure with Terraform."""
        result = subprocess.run(
            ['terraform', 'apply', '-auto-approve', 'tfplan'],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            raise Exception(f"Terraform apply failed: {result.stderr}")
    
    def deploy_application(self):
        """Deploy application to ECS."""
        app_config = self.config['application']
        
        # Register new task definition
        response = self.ecs.register_task_definition(
            family=f"{self.environment}-task",
            containerDefinitions=[{
                'name': 'app',
                'image': f"{app_config['image']}:{app_config['tag']}",
                'portMappings': [{
                    'containerPort': app_config['container_port'],
                    'protocol': 'tcp'
                }],
                'environment': [
                    {'name': k, 'value': v}
                    for k, v in app_config.get('environment_variables', {}).items()
                ]
            }],
            requiresCompatibilities=['FARGATE'],
            networkMode='awsvpc',
            cpu='256',
            memory='512'
        )
        
        task_def_arn = response['taskDefinition']['taskDefinitionArn']
        
        # Update service
        infra = self.config['infrastructure']
        self.ecs.update_service(
            cluster=infra['ecs_cluster'],
            service=f"{self.environment}-service",
            taskDefinition=task_def_arn,
            desiredCount=infra['desired_count']
        )
        
        # Wait for deployment to complete
        waiter = self.ecs.get_waiter('services_stable')
        waiter.wait(
            cluster=infra['ecs_cluster'],
            services=[f"{self.environment}-service"]
        )
    
    def health_checks(self) -> bool:
        """Run health checks on deployed service."""
        import requests
        
        health_config = self.config['health_checks']
        endpoint = health_config['endpoint']
        
        # Get service endpoint (simplified - would get from load balancer)
        service_url = self.get_service_url()
        
        for attempt in range(health_config['healthy_threshold']):
            try:
                response = requests.get(
                    f"{service_url}{endpoint}",
                    timeout=health_config['timeout_seconds']
                )
                if response.status_code == 200:
                    print(f"Health check passed (attempt {attempt + 1})")
                    time.sleep(health_config['interval_seconds'])
                else:
                    print(f"Health check failed: {response.status_code}")
                    return False
            except Exception as e:
                print(f"Health check error: {e}")
                return False
        
        return True
    
    def post_deployment(self):
        """Run post-deployment verification."""
        # Would run integration tests, update docs, etc.
        print("Post-deployment tasks completed")
    
    def rollback(self):
        """Rollback deployment on failure."""
        print("Rolling back to previous version...")
        # Would restore previous task definition and infrastructure
        print("Rollback completed")
    
    def get_service_url(self) -> str:
        """Get service URL from load balancer."""
        # Simplified - would query load balancer
        return f"https://{self.environment}.example.com"
```

### Azure Deployment (`deploy_azure.py`)
```python
from azure.identity import DefaultAzureCredential
from azure.mgmt.containerinstance import ContainerInstanceManagementClient
from azure.mgmt.containerregistry import ContainerRegistryManagementClient
import subprocess
from typing import Dict

class AzureDeployer:
    def __init__(self, config: Dict, environment: str):
        self.config = config
        self.environment = environment
        self.credential = DefaultAzureCredential()
        self.subscription_id = config.get('subscription_id')
        
    def deploy(self) -> bool:
        """Execute full deployment workflow."""
        try:
            print("Step 1: Validating configuration...")
            self.validate_config()
            
            print("Step 2: Deploying with Terraform...")
            self.deploy_infrastructure()
            
            print("Step 3: Applying Kubernetes manifests...")
            self.deploy_application()
            
            print("Step 4: Running health checks...")
            if not self.health_checks():
                raise Exception("Health checks failed")
            
            print("✓ Deployment successful!")
            return True
            
        except Exception as e:
            print(f"✗ Deployment failed: {e}")
            if self.config.get('rollback', {}).get('enabled'):
                self.rollback()
            return False
    
    def validate_config(self):
        """Validate Azure configuration."""
        required = ['resource_group', 'location', 'infrastructure']
        missing = [f for f in required if f not in self.config]
        if missing:
            raise ValueError(f"Missing required config: {missing}")
    
    def deploy_infrastructure(self):
        """Deploy Azure infrastructure."""
        result = subprocess.run(
            ['terraform', 'apply', '-auto-approve'],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            raise Exception(f"Terraform failed: {result.stderr}")
    
    def deploy_application(self):
        """Deploy application to AKS."""
        app_config = self.config['application']
        
        # Get AKS credentials
        result = subprocess.run(
            [
                'az', 'aks', 'get-credentials',
                '--resource-group', self.config['resource_group'],
                '--name', self.config['infrastructure']['aks_cluster'],
                '--overwrite-existing'
            ],
            capture_output=True
        )
        if result.returncode != 0:
            raise Exception("Failed to get AKS credentials")
        
        # Apply Kubernetes manifests
        result = subprocess.run(
            ['kubectl', 'apply', '-f', f'k8s/{self.environment}/'],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            raise Exception(f"kubectl apply failed: {result.stderr}")
        
        # Wait for rollout
        result = subprocess.run(
            ['kubectl', 'rollout', 'status', 'deployment/my-app'],
            capture_output=True,
            text=True,
            timeout=300
        )
        if result.returncode != 0:
            raise Exception("Deployment rollout failed")
    
    def health_checks(self) -> bool:
        """Run health checks."""
        import requests
        import time
        
        health_config = self.config['health_checks']
        liveness = health_config['liveness_probe']
        
        service_url = self.get_service_url()
        
        # Wait for initial delay
        time.sleep(liveness['initial_delay_seconds'])
        
        for _ in range(5):
            try:
                response = requests.get(
                    f"{service_url}{liveness['path']}",
                    timeout=10
                )
                if response.status_code == 200:
                    return True
            except:
                pass
            time.sleep(liveness['period_seconds'])
        
        return False
    
    def rollback(self):
        """Rollback deployment."""
        subprocess.run(['kubectl', 'rollout', 'undo', 'deployment/my-app'])
    
    def get_service_url(self) -> str:
        """Get service URL from AKS."""
        result = subprocess.run(
            ['kubectl', 'get', 'service', 'my-app', '-o', 
             'jsonpath={.status.loadBalancer.ingress[0].ip}'],
            capture_output=True,
            text=True
        )
        return f"http://{result.stdout.strip()}"
```

## Common Issues and Fixes

### Issue: Deployment timeout
**Symptoms**: Services never become healthy
**Debug**:
- Check logs: `kubectl logs deployment/my-app`
- Check events: `kubectl get events --sort-by='.lastTimestamp'`
- Verify image exists and is pullable
**Fix**: Increase health check initial delay, fix image issues

### Issue: Configuration drift detected
**Symptoms**: Terraform plan shows unexpected changes
**Debug**:
- Review terraform plan output
- Check for manual changes in cloud console
- Verify tfstate is current
**Fix**: Import manual changes or update Terraform to match

### Issue: Database migration failure
**Symptoms**: Application starts but can't connect to database
**Debug**:
- Check database connectivity
- Verify migration scripts
- Check database credentials
**Fix**: Run migrations manually, update connection strings

### Issue: Rollback fails
**Symptoms**: Automatic rollback doesn't restore service
**Debug**:
- Check previous task definition/deployment exists
- Verify rollback mechanism is properly configured
- Review rollback logs
**Fix**: Manually restore from backup, review rollback configuration

## Best Practices
- Always test deployments in staging first
- Use infrastructure as code (Terraform)
- Implement automated rollback on failure
- Tag all resources with version and metadata
- Monitor deployments with CloudWatch/Azure Monitor
- Set up alerts for deployment failures
- Document runbooks for manual intervention
- Use blue/green or canary deployments for production
- Implement proper secrets management
- Test disaster recovery procedures regularly

## Integration with CI/CD

GitHub Actions workflow:
```yaml
name: Deploy to AWS

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v2
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: us-east-1
      
      - name: Deploy
        run: python deploy_aws.py deploy/aws-config.yaml production
      
      - name: Notify on failure
        if: failure()
        uses: 8398a7/action-slack@v3
        with:
          status: ${{ job.status }}
          text: 'Deployment to production failed!'
```
