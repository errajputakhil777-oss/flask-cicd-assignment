# Flask CI/CD Pipeline on AWS

## Project Overview

This project demonstrates an automated CI/CD pipeline for a Flask-based Student Management Application using GitHub Actions, Docker, Amazon ECR, Amazon EC2, MongoDB and AWS Systems Manager.

## Technology Stack

- Python 3.12

- Flask

- MongoDB 7.0

- Pytest

- Docker

- GitHub Actions

- Amazon ECR

- Amazon EC2

- AWS IAM and OIDC

- AWS Systems Manager

- Gmail SMTP

## CI/CD Pipeline Architecture

GitHub Push to Main

    -> Automated Pytest Tests

    -> Docker Image Build

    -> Amazon ECR Push

    -> EC2 Deployment using SSM

    -> Application Health Verification

    -> Success or Failure Email

## Application Features

- View students

- Add students

- Update student information

- Delete students

- Application health endpoint

## Prerequisites

- Python 3.12

- Docker

- MongoDB

- GitHub repository

- AWS account

- Amazon ECR repository

- EC2 instance with Docker installed

- SSM Agent and appropriate IAM permissions

## Local Setup

Install dependencies:

```bash

pip install -r requirements.txt

```

Start a local MongoDB instance on port 27017.

Run automated tests:

```bash

python -m pytest -v

```

Start the Flask application:

```bash

python app.py

```

Application URL:

http://localhost:8000

Health endpoint:

http://localhost:8000/health

Expected health response:

```json

{"status": "healthy"}

```

## Automated Testing

The application includes five automated tests:

1\. Homepage test

2\. Add student test

3\. Update student test

4\. Delete student test

5\. Health endpoint test

Tests use an isolated MongoDB test database.

Failed tests prevent the Docker build and deployment stages from executing.

## GitHub Actions Configuration

Configure the following repository variables:

| Variable | Description |

|---|---|

| AWS_REGION | AWS deployment region |

| AWS_ROLE_ARN | GitHub OIDC IAM role ARN |

| ECR_REPOSITORY | Amazon ECR repository name |

| EC2_INSTANCE_ID | Target EC2 instance ID |

Configure the following repository secrets:

| Secret | Description |

|---|---|

| SMTP_USERNAME | Sender email address |

| SMTP_PASSWORD | SMTP application password |

| EMAIL_TO | Notification recipient |

Never commit credentials or passwords to the repository.

## AWS Infrastructure

- Region: us-east-1

- ECR repository: flask-cicd-app

- EC2 server: flask-cicd-server

- Application container: flask-cicd-app

- Database container: mongodb

- Docker network: flask-cicd-network

- Application port: 8000

## AWS Authentication and Security

GitHub Actions authenticates with AWS using OpenID Connect (OIDC).

The IAM trust policy restricts authentication to the assignment repository and main branch.

The deployment uses AWS Systems Manager Run Command instead of SSH.

Permanent AWS access keys and SSH private keys are not required.

## Docker Image Build

Every pipeline execution builds a Docker image tagged with the full Git commit SHA.

The image is pushed to Amazon ECR.

This provides traceability between source code and deployed application versions.

## Deployment Strategy

The automated deployment performs the following operations:

1\. Authenticate with Amazon ECR.

2\. Pull the new commit-specific Docker image.

3\. Record the existing Flask container ID.

4\. Stop and remove the existing Flask container.

5\. Start a replacement Flask container.

6\. Compare the old and new container IDs.

7\. Preserve the existing MongoDB container.

## Deployment Verification

The pipeline verifies:

- The deployed Docker image matches the expected commit.

- The application health endpoint responds successfully.

- The homepage responds successfully and accesses MongoDB.

A failed verification causes the pipeline to fail.

## Manual Deployment

On the EC2 instance, authenticate with ECR:

```bash

aws ecr get-login-password --region us-east-1 | \

docker login --username AWS --password-stdin YOUR_ECR_REGISTRY

```

Ensure the Docker network and MongoDB container already exist.

Pull the required image before replacing the application:

```bash

docker pull YOUR_IMAGE_URI

docker rm -f flask-cicd-app

docker run -d \

  --name flask-cicd-app \

  --network flask-cicd-network \

  --restart unless-stopped \

  -p 8000:8000 \

  -e MONGO_URI=mongodb://mongodb:27017/studentdb \

  YOUR_IMAGE_URI

```

Verify the deployment:

```bash

docker ps

curl -fsS http://localhost:8000/health

curl -fsS http://localhost:8000/

```

Replace the placeholder registry and image URI with the actual ECR values.

## Email Notifications

The pipeline is configured to send customized success and failure notifications using Gmail SMTP.

Notifications include:

- Overall pipeline status

- Repository and branch

- Git commit SHA

- Docker image tag

- EC2 deployment target

- Individual pipeline stage results

- Failed stages

- GitHub Actions pipeline URL

## Triggering the Pipeline

The pipeline runs automatically whenever code is pushed to the main branch.

It can also be triggered manually from the GitHub Actions tab.

## Known Limitations

- Automatic rollback is not currently implemented.

- Flask container replacement may cause brief downtime.

- Failed deployments may require manual recovery.

- The Flask development server is used for this assignment.

## Validation Status

- Local automated tests: 5 passed

- Manual Docker deployment: Verified

- Manual ECR image push: Verified

- EC2 application health: Verified

- MongoDB integration: Verified

- Automated CI/CD execution: Pending validation

- Success and failure emails: Pending validation

## Author

Akhil Kumar

Multi-Cloud Architecture and DevOps Project
