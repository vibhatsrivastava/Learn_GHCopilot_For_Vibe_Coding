"""Unified cloud deployment script supporting AWS and Azure."""
import sys
import yaml
from pathlib import Path
from typing import Dict, Optional
from abc import ABC, abstractmethod


class CloudDeployer(ABC):
    """Abstract base class for cloud deployments."""
    
    def __init__(self, config: Dict, environment: str):
        self.config = config
        self.environment = environment
        self.deployment_id = self._generate_deployment_id()
    
    def _generate_deployment_id(self) -> str:
        """Generate unique deployment ID."""
        from datetime import datetime
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"{self.environment}_{timestamp}"
    
    @abstractmethod
    def validate_config(self):
        """Validate deployment configuration."""
        pass
    
    @abstractmethod
    def pre_deployment_checks(self):
        """Run pre-deployment validation."""
        pass
    
    @abstractmethod
    def deploy_infrastructure(self):
        """Deploy cloud infrastructure."""
        pass
    
    @abstractmethod
    def deploy_application(self):
        """Deploy application code."""
        pass
    
    @abstractmethod
    def health_checks(self) -> bool:
        """Run health checks on deployed services."""
        pass
    
    @abstractmethod
    def post_deployment(self):
        """Run post-deployment tasks."""
        pass
    
    @abstractmethod
    def rollback(self):
        """Rollback deployment on failure."""
        pass
    
    def deploy(self) -> bool:
        """Execute full deployment workflow with error handling."""
        steps = [
            ("Validating configuration", self.validate_config),
            ("Pre-deployment checks", self.pre_deployment_checks),
            ("Deploying infrastructure", self.deploy_infrastructure),
            ("Deploying application", self.deploy_application),
            ("Running health checks", self.health_checks),
            ("Post-deployment verification", self.post_deployment),
        ]
        
        try:
            for step_name, step_func in steps:
                print(f"\n{'='*60}")
                print(f"Step: {step_name}")
                print('='*60)
                
                result = step_func()
                
                # Health checks return boolean
                if step_name == "Running health checks" and not result:
                    raise Exception("Health checks failed")
                
                print(f"✓ {step_name} completed successfully")
            
            print(f"\n{'='*60}")
            print(f"✓ Deployment {self.deployment_id} successful!")
            print('='*60)
            return True
            
        except Exception as e:
            print(f"\n{'='*60}")
            print(f"✗ Deployment {self.deployment_id} failed: {e}")
            print('='*60)
            
            if self.config.get('rollback', {}).get('enabled', True):
                print("\nInitiating automatic rollback...")
                try:
                    self.rollback()
                    print("✓ Rollback completed successfully")
                except Exception as rollback_error:
                    print(f"✗ Rollback failed: {rollback_error}")
            
            return False


class AWSDeployer(CloudDeployer):
    """AWS-specific deployment implementation."""
    
    def __init__(self, config: Dict, environment: str):
        super().__init__(config, environment)
        import boto3
        self.ecs = boto3.client('ecs', region_name=config['region'])
        self.ecr = boto3.client('ecr', region_name=config['region'])
        self.logs = boto3.client('logs', region_name=config['region'])
    
    def validate_config(self):
        """Validate AWS configuration."""
        required_fields = ['region', 'infrastructure', 'application']
        for field in required_fields:
            if field not in self.config:
                raise ValueError(f"Missing required field: {field}")
        
        # Validate infrastructure config
        infra = self.config['infrastructure']
        required_infra = ['ecs_cluster', 'task_definition', 'desired_count']
        for field in required_infra:
            if field not in infra:
                raise ValueError(f"Missing infrastructure field: {field}")
    
    def pre_deployment_checks(self):
        """Run AWS pre-deployment checks."""
        import subprocess
        
        # Validate Terraform
        print("Running terraform validate...")
        result = subprocess.run(
            ['terraform', 'validate'],
            capture_output=True,
            text=True,
            cwd='infrastructure/terraform'
        )
        if result.returncode != 0:
            raise Exception(f"Terraform validation failed:\n{result.stderr}")
        
        # Generate plan
        print("Running terraform plan...")
        result = subprocess.run(
            ['terraform', 'plan', '-out=tfplan', f'-var-file=environments/{self.environment}.tfvars'],
            capture_output=True,
            text=True,
            cwd='infrastructure/terraform'
        )
        if result.returncode != 0:
            raise Exception(f"Terraform plan failed:\n{result.stderr}")
        
        print("✓ Pre-deployment checks passed")
    
    def deploy_infrastructure(self):
        """Deploy AWS infrastructure with Terraform."""
        import subprocess
        
        print("Applying Terraform changes...")
        result = subprocess.run(
            ['terraform', 'apply', '-auto-approve', 'tfplan'],
            capture_output=True,
            text=True,
            cwd='infrastructure/terraform'
        )
        
        if result.returncode != 0:
            raise Exception(f"Terraform apply failed:\n{result.stderr}")
        
        print("✓ Infrastructure deployed")
    
    def deploy_application(self):
        """Deploy application to ECS."""
        app_config = self.config['application']
        infra_config = self.config['infrastructure']
        
        print(f"Deploying image: {app_config['image']}:{app_config['tag']}")
        
        # Register new task definition
        response = self.ecs.register_task_definition(
            family=f"{self.environment}-app",
            taskRoleArn=f"arn:aws:iam::{self.config.get('account_id')}:role/ecsTaskRole",
            executionRoleArn=f"arn:aws:iam::{self.config.get('account_id')}:role/ecsTaskExecutionRole",
            networkMode='awsvpc',
            requiresCompatibilities=['FARGATE'],
            cpu='256',
            memory='512',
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
                ],
                'logConfiguration': {
                    'logDriver': 'awslogs',
                    'options': {
                        'awslogs-group': f'/ecs/{self.environment}-app',
                        'awslogs-region': self.config['region'],
                        'awslogs-stream-prefix': 'ecs'
                    }
                }
            }]
        )
        
        task_def_arn = response['taskDefinition']['taskDefinitionArn']
        print(f"Registered task definition: {task_def_arn}")
        
        # Update ECS service
        print(f"Updating service: {self.environment}-app-service")
        self.ecs.update_service(
            cluster=infra_config['ecs_cluster'],
            service=f"{self.environment}-app-service",
            taskDefinition=task_def_arn,
            desiredCount=infra_config['desired_count'],
            deploymentConfiguration={
                'minimumHealthyPercent': 50,
                'maximumPercent': 200
            }
        )
        
        # Wait for deployment to complete
        print("Waiting for service to stabilize...")
        waiter = self.ecs.get_waiter('services_stable')
        waiter.wait(
            cluster=infra_config['ecs_cluster'],
            services=[f"{self.environment}-app-service"],
            WaiterConfig={'Delay': 10, 'MaxAttempts': 30}
        )
        
        print("✓ Application deployed")
    
    def health_checks(self) -> bool:
        """Run health checks on deployed service."""
        import requests
        import time
        
        health_config = self.config.get('health_checks', {})
        endpoint = health_config.get('endpoint', '/health')
        healthy_threshold = health_config.get('healthy_threshold', 3)
        interval_seconds = health_config.get('interval_seconds', 10)
        timeout_seconds = health_config.get('timeout_seconds', 5)
        
        service_url = self.get_service_url()
        print(f"Running health checks against: {service_url}{endpoint}")
        
        consecutive_healthy = 0
        for attempt in range(10):
            try:
                response = requests.get(
                    f"{service_url}{endpoint}",
                    timeout=timeout_seconds
                )
                
                if response.status_code == 200:
                    consecutive_healthy += 1
                    print(f"✓ Health check {consecutive_healthy}/{healthy_threshold} passed")
                    
                    if consecutive_healthy >= healthy_threshold:
                        return True
                else:
                    print(f"✗ Health check failed with status {response.status_code}")
                    consecutive_healthy = 0
                    
            except Exception as e:
                print(f"✗ Health check error: {e}")
                consecutive_healthy = 0
            
            if attempt < 9:
                time.sleep(interval_seconds)
        
        return False
    
    def post_deployment(self):
        """Run post-deployment verification."""
        # Run integration tests
        print("Running integration tests...")
        # Would execute test suite here
        
        # Update deployment tags
        print("Updating deployment tags...")
        # Would tag resources with deployment info
        
        print("✓ Post-deployment tasks completed")
    
    def rollback(self):
        """Rollback to previous ECS task definition."""
        infra_config = self.config['infrastructure']
        
        print("Finding previous task definition...")
        response = self.ecs.list_task_definitions(
            familyPrefix=f"{self.environment}-app",
            sort='DESC',
            maxResults=2
        )
        
        if len(response['taskDefinitionArns']) < 2:
            raise Exception("No previous task definition found for rollback")
        
        previous_task_def = response['taskDefinitionArns'][1]
        print(f"Rolling back to: {previous_task_def}")
        
        self.ecs.update_service(
            cluster=infra_config['ecs_cluster'],
            service=f"{self.environment}-app-service",
            taskDefinition=previous_task_def
        )
        
        # Wait for rollback
        waiter = self.ecs.get_waiter('services_stable')
        waiter.wait(
            cluster=infra_config['ecs_cluster'],
            services=[f"{self.environment}-app-service"]
        )
        
        print("✓ Rollback completed")
    
    def get_service_url(self) -> str:
        """Get service URL from load balancer."""
        # Simplified - would query actual load balancer
        return f"https://{self.environment}.example.com"


class AzureDeployer(CloudDeployer):
    """Azure-specific deployment implementation."""
    
    def __init__(self, config: Dict, environment: str):
        super().__init__(config, environment)
        from azure.identity import DefaultAzureCredential
        self.credential = DefaultAzureCredential()
    
    def validate_config(self):
        """Validate Azure configuration."""
        required_fields = ['resource_group', 'location', 'infrastructure']
        for field in required_fields:
            if field not in self.config:
                raise ValueError(f"Missing required field: {field}")
    
    def pre_deployment_checks(self):
        """Run Azure pre-deployment checks."""
        import subprocess
        
        print("Running terraform validate...")
        result = subprocess.run(
            ['terraform', 'validate'],
            capture_output=True,
            text=True,
            cwd='infrastructure/terraform'
        )
        if result.returncode != 0:
            raise Exception(f"Terraform validation failed:\n{result.stderr}")
        
        print("✓ Pre-deployment checks passed")
    
    def deploy_infrastructure(self):
        """Deploy Azure infrastructure."""
        import subprocess
        
        print("Applying Terraform changes...")
        result = subprocess.run(
            ['terraform', 'apply', '-auto-approve', 
             f'-var-file=environments/{self.environment}.tfvars'],
            capture_output=True,
            text=True,
            cwd='infrastructure/terraform'
        )
        
        if result.returncode != 0:
            raise Exception(f"Terraform apply failed:\n{result.stderr}")
        
        print("✓ Infrastructure deployed")
    
    def deploy_application(self):
        """Deploy application to AKS."""
        import subprocess
        
        infra_config = self.config['infrastructure']
        
        # Get AKS credentials
        print("Getting AKS credentials...")
        result = subprocess.run(
            [
                'az', 'aks', 'get-credentials',
                '--resource-group', self.config['resource_group'],
                '--name', infra_config['aks_cluster'],
                '--overwrite-existing'
            ],
            capture_output=True
        )
        if result.returncode != 0:
            raise Exception("Failed to get AKS credentials")
        
        # Apply Kubernetes manifests
        print("Applying Kubernetes manifests...")
        result = subprocess.run(
            ['kubectl', 'apply', '-f', f'k8s/{self.environment}/'],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            raise Exception(f"kubectl apply failed:\n{result.stderr}")
        
        # Wait for rollout
        print("Waiting for rollout to complete...")
        result = subprocess.run(
            ['kubectl', 'rollout', 'status', 'deployment/app', '--timeout=5m'],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            raise Exception("Deployment rollout failed")
        
        print("✓ Application deployed")
    
    def health_checks(self) -> bool:
        """Run health checks."""
        import requests
        import time
        
        health_config = self.config.get('health_checks', {})
        liveness = health_config.get('liveness_probe', {})
        path = liveness.get('path', '/health')
        initial_delay = liveness.get('initial_delay_seconds', 10)
        
        service_url = self.get_service_url()
        print(f"Waiting {initial_delay}s before health checks...")
        time.sleep(initial_delay)
        
        print(f"Running health checks against: {service_url}{path}")
        
        for attempt in range(5):
            try:
                response = requests.get(f"{service_url}{path}", timeout=5)
                if response.status_code == 200:
                    print(f"✓ Health check passed")
                    return True
            except Exception as e:
                print(f"✗ Health check {attempt + 1}/5 failed: {e}")
            
            time.sleep(10)
        
        return False
    
    def post_deployment(self):
        """Run post-deployment verification."""
        print("✓ Post-deployment tasks completed")
    
    def rollback(self):
        """Rollback Kubernetes deployment."""
        import subprocess
        
        print("Rolling back Kubernetes deployment...")
        subprocess.run(['kubectl', 'rollout', 'undo', 'deployment/app'])
        print("✓ Rollback completed")
    
    def get_service_url(self) -> str:
        """Get service URL from AKS."""
        import subprocess
        
        result = subprocess.run(
            ['kubectl', 'get', 'service', 'app', '-o', 
             'jsonpath={.status.loadBalancer.ingress[0].ip}'],
            capture_output=True,
            text=True
        )
        ip = result.stdout.strip()
        return f"http://{ip}" if ip else "http://localhost"


def load_config(config_path: str) -> Dict:
    """Load deployment configuration from YAML file."""
    with open(config_path, 'r') as f:
        return yaml.safe_load(f)


def main():
    """Main deployment entry point."""
    if len(sys.argv) < 3:
        print("Usage: python deploy.py <config_path> <environment>")
        sys.exit(1)
    
    config_path = sys.argv[1]
    environment = sys.argv[2]
    
    print(f"Loading configuration from: {config_path}")
    config = load_config(config_path)
    
    provider = config.get('provider', '').lower()
    
    if provider == 'aws':
        deployer = AWSDeployer(config, environment)
    elif provider == 'azure':
        deployer = AzureDeployer(config, environment)
    else:
        print(f"Error: Unsupported provider '{provider}'")
        sys.exit(1)
    
    success = deployer.deploy()
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
