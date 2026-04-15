---
name: 'Terraform Standards'
description: 'Infrastructure as Code conventions for Terraform'
applyTo: '**/*.tf'
---

# Terraform Infrastructure Standards

## File Structure
```
infrastructure/
├── modules/
│   ├── vpc/
│   │   ├── main.tf
│   │   ├── variables.tf
│   │   ├── outputs.tf
│   │   └── README.md
│   └── ec2/
├── environments/
│   ├── dev/
│   ├── staging/
│   └── prod/
├── main.tf
├── variables.tf
├── outputs.tf
└── terraform.tfvars (not committed)
```

## Naming Conventions
- **Modules**: `{env}-{resource}-{purpose}` (e.g., `prod-ec2-web`)
- **Variables**: `snake_case`
- **Resources**: `snake_case`
- **Outputs**: `snake_case`

## Module Standards

### Required Files
Every module must have:
- `main.tf` - Primary resources
- `variables.tf` - Input variables
- `outputs.tf` - Output values
- `README.md` - Module documentation

### Example Module Structure
```hcl
# modules/vpc/main.tf
resource "aws_vpc" "main" {
  cidr_block           = var.cidr_block
  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = merge(
    var.tags,
    {
      Name = "${var.environment}-vpc"
    }
  )
}

# modules/vpc/variables.tf
variable "environment" {
  description = "Environment name (dev, staging, prod)"
  type        = string
  
  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "Environment must be dev, staging, or prod."
  }
}

variable "cidr_block" {
  description = "CIDR block for VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "tags" {
  description = "Common tags to apply to all resources"
  type        = map(string)
  default     = {}
}

# modules/vpc/outputs.tf
output "vpc_id" {
  description = "ID of the VPC"
  value       = aws_vpc.main.id
}

output "vpc_cidr" {
  description = "CIDR block of the VPC"
  value       = aws_vpc.main.cidr_block
}
```

## State Management
- **Backend**: Always use remote state (S3 + DynamoDB locking)
- **State file**: Never commit terraform.tfstate
- **Locking**: Enable state locking to prevent concurrent modifications

```hcl
terraform {
  backend "s3" {
    bucket         = "mycompany-terraform-state"
    key            = "prod/terraform.tfstate"
    region         = "us-east-1"
    dynamodb_table = "terraform-locks"
    encrypt        = true
  }
}
```

## Provider Versions
Always pin provider versions:
```hcl
terraform {
  required_version = ">= 1.5.0"
  
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}
```

## Tagging Strategy
All resources must include these tags:
```hcl
locals {
  common_tags = {
    Environment = var.environment
    Project     = var.project_name
    ManagedBy   = "Terraform"
    Owner       = var.owner_email
    CostCenter  = var.cost_center
  }
}

resource "aws_instance" "example" {
  # ... other configuration ...
  tags = merge(local.common_tags, {
    Name = "${var.environment}-web-server"
  })
}
```

## Variable Validation
Add validation for critical variables:
```hcl
variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  
  validation {
    condition     = can(regex("^t3\\.", var.instance_type))
    error_message = "Only t3 instance types are allowed."
  }
}
```

## Security Best Practices
- ✅ Enable encryption at rest
- ✅ Use secrets manager for sensitive data
- ✅ Follow least privilege for IAM
- ✅ Enable logging and monitoring
- ❌ Never hardcode credentials
- ❌ Avoid public S3 buckets

## Code Quality
- Run `terraform fmt` before committing
- Run `terraform validate` to check syntax
- Use `tfsec` for security scanning
- Use `checkov` for policy compliance

## Documentation
Each module's README.md should include:
```markdown
# Module Name

## Description
Brief description of what the module does.

## Usage
\`\`\`hcl
module "vpc" {
  source = "./modules/vpc"
  
  environment = "prod"
  cidr_block  = "10.0.0.0/16"
}
\`\`\`

## Inputs
| Name | Description | Type | Default | Required |
|------|-------------|------|---------|----------|

## Outputs
| Name | Description |
|------|-------------|
```

## Example Main Configuration
```hcl
# main.tf
terraform {
  required_version = ">= 1.5.0"
  
  backend "s3" {
    bucket = "terraform-state"
    key    = "prod/main.tfstate"
    region = "us-east-1"
  }
}

provider "aws" {
  region = var.aws_region
  
  default_tags {
    tags = local.common_tags
  }
}

module "vpc" {
  source = "./modules/vpc"
  
  environment = var.environment
  cidr_block  = var.vpc_cidr
  tags        = local.common_tags
}

module "ec2" {
  source = "./modules/ec2"
  
  vpc_id      = module.vpc.vpc_id
  environment = var.environment
  tags        = local.common_tags
}
```
