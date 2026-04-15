---
name: 'generate-terraform-module'
description: 'Create Terraform module with proper structure'
argument-hint: '[module name] [provider]'
tools: ['createFile']
---

Generate a complete Terraform module for **${input:moduleName}** using **${input:provider:aws}** provider.

## Module Structure

Create the following files in `modules/${input:moduleName}/`:

### 1. main.tf - Resources
Define all infrastructure resources following these conventions:
- Pin provider versions
- Use locals for common values
- Include required tags
- Use descriptive resource names

### 2. variables.tf - Input Variables
Define all configurable inputs:
- Add descriptions for every variable
- Set sensible defaults where appropriate
- Add validation rules for critical variables
- Use proper types (string, number, bool, list, map)

### 3. outputs.tf - Output Values
Export useful values:
- Resource IDs
- ARNs
- Endpoints/URLs
- Any values needed by other modules

### 4. README.md - Documentation
Module documentation including:
- Purpose and description
- Usage example
- Input variables table
- Output values table
- Requirements (provider versions)

## Template Structure

### main.tf
```hcl
terraform {
  required_version = ">= 1.5.0"
  
  required_providers {
    ${input:provider} = {
      source  = "hashicorp/${input:provider}"
      version = "~> 5.0"
    }
  }
}

locals {
  common_tags = merge(
    var.tags,
    {
      Module    = "${input:moduleName}"
      ManagedBy = "Terraform"
    }
  )
}

# Main resources here
resource "${input:provider}_xxx" "main" {
  # Configuration
  
  tags = local.common_tags
}
```

### variables.tf
```hcl
variable "environment" {
  description = "Environment name (dev, staging, prod)"
  type        = string
  
  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "Environment must be dev, staging, or prod."
  }
}

variable "name" {
  description = "Name prefix for resources"
  type        = string
}

variable "tags" {
  description = "Additional tags to apply to resources"
  type        = map(string)
  default     = {}
}
```

### outputs.tf
```hcl
output "id" {
  description = "ID of the created resource"
  value       = ${input:provider}_xxx.main.id
}

output "arn" {
  description = "ARN of the created resource"
  value       = ${input:provider}_xxx.main.arn
}
```

### README.md
```markdown
# ${input:moduleName} Module

## Description
[Describe what this module creates and its purpose]

## Usage
\`\`\`hcl
module "${input:moduleName}" {
  source = "./modules/${input:moduleName}"
  
  environment = "prod"
  name        = "my-app"
  
  tags = {
    Project = "MyProject"
  }
}
\`\`\`

## Requirements
| Name | Version |
|------|---------|
| terraform | >= 1.5.0 |
| ${input:provider} | ~> 5.0 |

## Inputs
| Name | Description | Type | Default | Required |
|------|-------------|------|---------|----------|
| environment | Environment name | string | n/a | yes |
| name | Name prefix | string | n/a | yes |
| tags | Additional tags | map(string) | {} | no |

## Outputs
| Name | Description |
|------|-------------|
| id | Resource ID |
| arn | Resource ARN |
```

## Best Practices
- Use consistent naming: `${var.environment}-${var.name}-${resource_type}`
- Always include required tags (Environment, Project, ManagedBy)
- Pin provider versions
- Add validation for critical variables
- Document all inputs and outputs
- Include usage examples

## Final Checklist
- [ ] main.tf with resources and tags
- [ ] variables.tf with descriptions and validation
- [ ] outputs.tf with useful exports
- [ ] README.md with complete documentation
- [ ] Provider versions pinned
- [ ] Variables validated
- [ ] Tags implemented
