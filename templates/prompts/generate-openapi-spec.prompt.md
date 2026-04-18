---
description: "Generate comprehensive OpenAPI 3.0 specification from requirements with schemas, examples, and validation rules"
---

# Generate OpenAPI Specification

Generate a complete, production-ready OpenAPI 3.0 specification for the feature described below.

## Feature Description

{{ feature_description }}

## Requirements

Create an OpenAPI 3.0 YAML file that includes:

### 1. API Information
- Title and description
- Version (use semantic versioning: MAJOR.MINOR.PATCH)
- Contact information
- License (if applicable)

### 2. Paths and Operations
For each endpoint:
- HTTP method (GET, POST, PUT, PATCH, DELETE)
- Summary and detailed description
- Request parameters (path, query, header)
- Request body schema (if applicable)
- Response schemas for all status codes (2xx, 4xx, 5xx)
- Tags for grouping

### 3. Component Schemas
- Reusable schema definitions
- Validation rules (required, min/max, patterns)
- Examples for each schema
- Clear descriptions for all fields

### 4. Security Schemes
- Authentication methods (OAuth2, Bearer, API Key)
- Security requirements per endpoint

### 5. Examples
- Request examples for each operation
- Response examples for success and error cases

## Template Structure

```yaml
openapi: 3.0.0
info:
  title: {{ API_NAME }}
  version: 1.0.0
  description: |
    {{ DETAILED_DESCRIPTION }}
  contact:
    name: {{ TEAM_NAME }}
    email: {{ TEAM_EMAIL }}

servers:
  - url: https://api.example.com/v1
    description: Production server
  - url: http://localhost:8000
    description: Development server

tags:
  - name: {{ TAG_NAME }}
    description: {{ TAG_DESCRIPTION }}

paths:
  /{{ resource }}:
    get:
      summary: List all {{ resources }}
      tags: [{{ TAG_NAME }}]
      parameters:
        - name: limit
          in: query
          schema:
            type: integer
            minimum: 1
            maximum: 100
            default: 20
        - name: offset
          in: query
          schema:
            type: integer
            minimum: 0
            default: 0
      responses:
        '200':
          description: Successful response
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    items:
                      $ref: '#/components/schemas/{{ ResourceName }}'
                  pagination:
                    $ref: '#/components/schemas/Pagination'
    
    post:
      summary: Create a new {{ resource }}
      tags: [{{ TAG_NAME }}]
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/{{ ResourceName }}Create'
      responses:
        '201':
          description: Resource created successfully
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/{{ ResourceName }}'
        '400':
          description: Invalid request data
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Error'
        '409':
          description: Resource already exists
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Error'

  /{{ resource }}/{id}:
    get:
      summary: Get {{ resource }} by ID
      tags: [{{ TAG_NAME }}]
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: integer
      responses:
        '200':
          description: Successful response
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/{{ ResourceName }}'
        '404':
          description: Resource not found
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Error'

components:
  schemas:
    {{ ResourceName }}:
      type: object
      required:
        - id
        - {{ required_field }}
      properties:
        id:
          type: integer
          description: Unique identifier
          example: 123
        {{ field_name }}:
          type: string
          description: {{ field_description }}
          minLength: 1
          maxLength: 500
          example: {{ field_example }}
        created_at:
          type: string
          format: date-time
          description: Creation timestamp
          example: 2026-04-18T10:30:00Z
        updated_at:
          type: string
          format: date-time
          description: Last update timestamp
          example: 2026-04-18T10:30:00Z

    {{ ResourceName }}Create:
      type: object
      required:
        - {{ required_field }}
      properties:
        {{ field_name }}:
          type: string
          description: {{ field_description }}
          minLength: 1
          maxLength: 500
          example: {{ field_example }}

    Pagination:
      type: object
      properties:
        total:
          type: integer
          description: Total number of items
        limit:
          type: integer
          description: Items per page
        offset:
          type: integer
          description: Number of items to skip
        has_more:
          type: boolean
          description: Whether more items are available

    Error:
      type: object
      required:
        - message
      properties:
        message:
          type: string
          description: Human-readable error message
          example: Invalid input data
        code:
          type: string
          description: Machine-readable error code
          example: INVALID_INPUT
        details:
          type: array
          items:
            type: object
            properties:
              field:
                type: string
              message:
                type: string

  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT

security:
  - BearerAuth: []
```

## Validation Rules

Ensure the generated specification:
- ✅ Follows OpenAPI 3.0 syntax
- ✅ Includes comprehensive examples
- ✅ Defines all possible error responses
- ✅ Uses component schemas for reusability
- ✅ Includes field-level validation (min/max, patterns)
- ✅ Documents authentication/authorization
- ✅ Uses semantic versioning
- ✅ Includes server URLs (prod/dev/staging)

## Output

Save the specification to: `specs/{{ feature_name }}/openapi.yaml`

Validate with: `npx @apidevtools/swagger-cli validate specs/{{ feature_name }}/openapi.yaml`
