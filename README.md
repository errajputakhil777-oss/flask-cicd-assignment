
# Flask CI/CD Pipeline on AWS

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20Application-black)
![Docker](https://img.shields.io/badge/Docker-Containerization-blue)
![AWS](https://img.shields.io/badge/AWS-Cloud-orange)
![Tests](https://img.shields.io/badge/Tests-13%20Passed-brightgreen)
![CI/CD](https://img.shields.io/badge/CI%2FCD-Verified-brightgreen)

## 1. Project Overview

This project demonstrates an automated end-to-end CI/CD pipeline
for a Flask-based Student Management Application using GitHub
Actions, Docker, Amazon ECR, Amazon EC2, MongoDB and AWS
Systems Manager.

The pipeline automatically tests, builds, packages, deploys and
verifies the application whenever code is pushed to the main
branch. Customized email notifications report successful and
failed pipeline executions.

### Project Objectives

- Automate application testing and deployment.
- Implement positive and negative automated test scenarios.
- Prevent deployment when automated tests fail.
- Build versioned Docker images using Git commit SHA tags.
- Store Docker images securely in Amazon ECR.
- Deploy updated application containers to Amazon EC2.
- Verify application availability after deployment.
- Send customized success and failure email notifications.
- Implement secure AWS authentication using GitHub OIDC.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application runtime |
| Flask | Web application framework |
| MongoDB 7.0 | Application database |
| Pytest | Automated testing |
| Docker | Application containerization |
| GitHub Actions | CI/CD automation |
| Amazon ECR | Docker image registry |
| Amazon EC2 | Application hosting |
| AWS IAM | Access and permission management |
| GitHub OIDC | Temporary AWS authentication |
| AWS Systems Manager | Remote deployment and verification |
| Gmail SMTP | Pipeline email notifications |

## 3. CI/CD Architecture

```mermaid
flowchart TD
    A[Developer Push to Main] --> B[GitHub Actions]
    B --> C[Install Dependencies]
    C --> D[Run 13 Pytest Tests]
    D --> E{Tests Passed?}
    E -->|Yes| F[Build SHA Tagged Docker Image]
    E -->|No| M[Send Failure Email]
    F --> G[Push Image to Amazon ECR]
    G --> H[Deploy to EC2 using SSM]
    H --> I[Replace Flask Container]
    I --> J[Verify Image and Application Health]
    J --> K{Verification Passed?}
    K -->|Yes| L[Send Success Email]
    K -->|No| M
    F -. Build Failure .-> M
    G -. Push Failure .-> M
    H -. Deployment Failure .-> M
    I -. Replacement Failure .-> M
```

### EC2 Application Architecture

```mermaid
flowchart TD
    A[User Browser] --> B[EC2 Port 8000]
    B --> C[Flask Docker Container]
    C --> D[Docker Private Network]
    D --> E[MongoDB Container]
    F[Amazon ECR] --> C
    G[AWS Systems Manager] --> C
```

## 4. Application Features

- View student records.
- Add new students.
- Update existing student information.
- Delete student records.
- Validate required form fields.
- Validate MongoDB ObjectIds.
- Handle nonexistent student records.
- Return appropriate HTTP 400 and 404 responses.
- Provide an application health endpoint.

## 5. Project Structure

```text
flask-cicd-assignment/
├── .github/
│   └── workflows/
│       └── flask-cicd.yml
├── screenshots/
├── templates/
├── app.py
├── test_app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## 6. Prerequisites

- Python 3.12
- Git
- Docker
- MongoDB 7.0
- GitHub account and repository
- AWS account
- Amazon ECR repository
- Amazon EC2 instance
- AWS CLI installed on EC2
- AWS Systems Manager Agent
- Appropriate AWS IAM permissions
- Gmail account with an SMTP application password

## 7. Local Application Setup

Clone the repository:

```bash
git clone https://github.com/errajputakhil777-oss/flask-cicd-assignment.git
cd flask-cicd-assignment
```

Create a Python virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

For Linux or macOS:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start MongoDB locally on port 27017.

Alternatively, start MongoDB using Docker if a local MongoDB
instance is not already running:

```bash
docker run -d --name mongodb-local -p 127.0.0.1:27017:27017 mongo:7.0
```

Run the automated tests:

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

## 8. Automated Testing

The application includes 13 automated tests consisting of
five positive scenarios and eight negative scenarios.

### Positive Test Cases

| Test Case | Expected Result |
|---|---|
| Home page | HTTP 200 |
| Add student | HTTP 200 after redirect |
| Update student | HTTP 200 after redirect |
| Delete student | HTTP 200 after redirect |
| Health endpoint | HTTP 200 |

### Negative Test Cases

| Test Case | Expected Result |
|---|---|
| Add student with missing fields | HTTP 400 |
| Add student with empty fields | HTTP 400 |
| Update invalid student ID | HTTP 400 |
| Update nonexistent student | HTTP 404 |
| Update student with missing fields | HTTP 400 |
| Delete invalid student ID | HTTP 400 |
| Delete nonexistent student | HTTP 404 |
| Access nonexistent route | HTTP 404 |

### Database Isolation

Automated tests use a separate MongoDB database:

```text
test_student_db
```

A database safety assertion prevents the test fixture from
modifying the application database.

Test data is created before each fixture-based test and the
test database is removed after execution.

### Verified Test Results

| Environment | Python Version | Result |
|---|---|---|
| Local Windows | 3.14.2 | 13 passed |
| GitHub Actions Linux | 3.12.16 | 13 passed |

GitHub Actions test execution time: 0.44 seconds in run #5.

Failed tests prevent Docker image creation, ECR push and
application deployment.

## 9. AWS Infrastructure Configuration

| Resource | Configuration |
|---|---|
| AWS Region | us-east-1 |
| ECR Repository | flask-cicd-app |
| EC2 Instance Name | flask-cicd-server |
| Application Container | flask-cicd-app |
| Database Container | mongodb |
| MongoDB Image | mongo:7.0 |
| Docker Network | flask-cicd-network |
| Application Port | 8000 |
| MongoDB Port | 27017, internal container network |
| Deployment Method | AWS Systems Manager Run Command |

### Amazon ECR

Create a private ECR repository named:

```text
flask-cicd-app
```

Docker images are tagged using the full Git commit SHA.

### Amazon EC2

Configure an EC2 instance with:

- Amazon Linux 2023.
- Docker installed and running.
- AWS CLI installed.
- AWS Systems Manager Agent running.
- An appropriate IAM instance profile.
- Network connectivity to ECR and Systems Manager.
- Inbound TCP port 8000 restricted to authorized client IPs.

MongoDB communicates with Flask through the Docker network.
The database port does not need to be exposed publicly.

## 10. IAM and AWS Authentication

### GitHub Actions IAM Role

GitHub Actions authenticates with AWS using OpenID Connect
(OIDC) instead of permanent AWS access keys.

OIDC identity provider:

```text
https://token.actions.githubusercontent.com
```

Audience:

```text
sts.amazonaws.com
```

The IAM trust policy restricts role assumption to the
assignment repository and its main branch.

The trust policy must match the actual GitHub OIDC subject
claim issued for the repository.

The GitHub Actions role requires:

- Permission to authenticate with Amazon ECR.
- Permission to upload and retrieve image layers.
- Permission to push images to the designated ECR repository.
- Permission to execute SSM Run Command on the target EC2 instance.
- Permission to retrieve SSM command execution results.

Permissions should be restricted to the required resources
where supported.

### EC2 IAM Instance Role

The EC2 instance requires an IAM instance profile with:

- AmazonEC2ContainerRegistryReadOnly, or equivalent
  restricted ECR pull permissions.
- AmazonSSMManagedInstanceCore.

These permissions allow EC2 to pull application images from
ECR and receive deployment commands through Systems Manager.

### Why AWS Systems Manager Instead of SSH?

AWS Systems Manager provides remote command execution without
requiring SSH private keys or publicly accessible SSH ports.

Benefits include:

- IAM-based access control.
- No SSH private keys stored in GitHub.
- Remote command execution status.
- Deployment logs.
- Reduced exposure of administrative network ports.

## 11. GitHub Secrets and Variables

Navigate to:

Settings > Secrets and variables > Actions

### Repository Secrets

| Secret | Description |
|---|---|
| AWS_ROLE_ARN | GitHub OIDC IAM role ARN |
| EC2_INSTANCE_ID | Target EC2 instance ID |
| SMTP_USERNAME | Gmail sender email |
| SMTP_PASSWORD | Gmail application password |
| EMAIL_TO | Notification recipient |

### Repository Variables

| Variable | Value |
|---|---|
| AWS_REGION | us-east-1 |
| ECR_REPOSITORY | flask-cicd-app |

Sensitive configuration is referenced through GitHub Secrets.

Permanent AWS access keys, SMTP passwords and SSH private
keys are not committed to the repository.

## 12. Docker Image Build and Versioning

The application uses a Python 3.12 slim Docker base image.

The Dockerfile installs application dependencies and starts
Flask on port 8000.

Each successful testing stage is followed by a Docker build
using the full Git commit SHA as the image tag.

Image naming convention:

```text
<account-id>.dkr.ecr.us-east-1.amazonaws.com/flask-cicd-app:<commit-sha>
```

This provides traceability between the source code, Docker
image and deployed application version.

The .dockerignore file excludes virtual environments,
Git metadata, environment files, screenshots and README
documentation from the Docker build context.

## 13. CI/CD Pipeline Stages

### Stage 1: Automated Testing

- Checkout the repository.
- Configure Python 3.12.
- Start a MongoDB service container.
- Install application dependencies.
- Execute all 13 Pytest tests.
- Stop downstream deployment jobs if testing fails.

### Stage 2: Docker Build

- Authenticate with AWS using OIDC.
- Authenticate with Amazon ECR.
- Build the Docker image.
- Tag the image using the full Git commit SHA.

### Stage 3: ECR Push

- Push the Docker image to Amazon ECR.
- Pass the image URI to downstream jobs.

### Stage 4: EC2 Deployment

- Execute deployment commands using AWS Systems Manager.
- Authenticate EC2 with Amazon ECR.
- Pull the new commit-specific Docker image.
- Record the existing Flask container ID.
- Remove the existing Flask container.
- Start the replacement Flask container.
- Verify that the container ID has changed.
- Preserve the existing MongoDB container.

### Stage 5: Deployment Verification

- Confirm the deployed image matches the expected commit.
- Verify the application health endpoint.
- Verify the homepage and database-backed application response.
- Retry application checks while the container initializes.
- Fail the verification job if checks remain unsuccessful.

The workflow propagates the SSM command execution failure
status back to GitHub Actions.

### Stage 6: Email Notification

The notification job runs regardless of whether earlier
pipeline stages succeed or fail.

Customized email notifications report the overall pipeline
result and individual stage statuses.

## 14. Manual EC2 Deployment

Connect to EC2 using AWS Systems Manager Session Manager.

For initial infrastructure setup, create the Docker network
if it does not already exist:

```bash
docker network inspect flask-cicd-network >/dev/null 2>&1 || \
docker network create flask-cicd-network
```

If the MongoDB container does not already exist, create it:

```bash
docker run -d \
  --name mongodb \
  --network flask-cicd-network \
  --restart unless-stopped \
  -v flask-mongodb-data:/data/db \
  mongo:7.0
```

Do not recreate or remove an existing MongoDB container
during normal application deployments.

Set the ECR registry and image URI:

```bash
export ECR_REGISTRY="<account-id>.dkr.ecr.us-east-1.amazonaws.com"
export IMAGE_URI="$ECR_REGISTRY/flask-cicd-app:<commit-sha>"
```

Replace the placeholders with the actual AWS account ID
and required Git commit SHA.

Authenticate with Amazon ECR:

```bash
aws ecr get-login-password --region us-east-1 | \
docker login --username AWS --password-stdin "$ECR_REGISTRY"
```

Pull the required image:

```bash
docker pull "$IMAGE_URI"
```

Remove the existing application container if present:

```bash
if docker container inspect flask-cicd-app >/dev/null 2>&1; then
  docker rm -f flask-cicd-app
fi
```

Start the application container:

```bash
docker run -d \
  --name flask-cicd-app \
  --network flask-cicd-network \
  --restart unless-stopped \
  -p 8000:8000 \
  -e MONGO_URI=mongodb://mongodb:27017/studentdb \
  "$IMAGE_URI"
```

Verify the deployment:

```bash
docker ps
curl -fsS http://localhost:8000/health
curl -fsS http://localhost:8000/
```

Allow the application time to initialize before running
the HTTP checks.

Expected health response:

```json
{"status": "healthy"}
```

## 15. Email Notifications

The pipeline sends customized notifications using Gmail
SMTP with STARTTLS encryption.

SMTP configuration:

- Server: smtp.gmail.com
- Port: 587
- Authentication: Gmail application password

### Success Notification

Subject:

```text
[SUCCESS] Flask CI/CD Pipeline
```

### Failure Notification

Subject:

```text
[FAILED] Flask CI/CD Pipeline
```

Notifications include:

- Overall pipeline status.
- Repository name.
- Git branch.
- Full Git commit SHA.
- Docker image URI and tag.
- AWS region.
- EC2 deployment target.
- Individual pipeline stage results.
- Failed stages.
- GitHub Actions pipeline URL.

## 16. Failure Demonstration

An intentional failing test was temporarily added to
demonstrate the CI/CD quality gate.

```python
def test_intentional_failure():
    assert False, "Intentional failure to demonstrate CI/CD quality gate"
```

The failed pipeline demonstrated that:

- Pytest returned a nonzero exit status.
- The Docker build and ECR push job was skipped.
- EC2 deployment was skipped.
- Deployment verification was skipped.
- A customized failure email was sent.
- The notification identified Automated Tests as the failed stage.

The intentional failing test was subsequently reverted,
and the pipeline returned to a successful state.

The intentional failure is not present in the final test suite.

## 17. Pipeline Execution Results

| Run | Description | Result |
|---|---|---|
| #1 | Initial successful CI/CD execution | Success |
| #2 | Intentional automated test failure | Failed as expected |
| #3 | Restore working application tests | Success |
| #4 | GitHub Secrets migration | Success |
| #5 | Input validation and 13 automated tests | Success |

### Latest Verified Application Run

- Pipeline run: #5
- Commit: 8bd6ebe
- Branch: main
- Automated tests: 13 passed
- Failed tests: 0
- Successful jobs: 5 out of 5
- Pipeline duration: 2 minutes 13 seconds

View pipeline execution history:

https://github.com/errajputakhil777-oss/flask-cicd-assignment/actions

## 18. Assignment Evidence

The following screenshots demonstrate successful pipeline
execution, deployment, testing and failure handling.

Screenshots were collected across multiple pipeline runs.

### 18.1 Successful CI/CD Pipeline

![Successful Pipeline](screenshots/01-pipeline-success.png)

### 18.2 Automated Test Results

![Pytest Results](screenshots/02-pytest-results.png)

### 18.3 Amazon ECR Docker Image

![Amazon ECR Image](screenshots/03-ecr-image.png)

### 18.4 EC2 Container Replacement

![Container Replacement](screenshots/04-container-replacement.png)

### 18.5 Deployment Health Verification

![Health Verification](screenshots/05-health-check.png)

### 18.6 Running Flask Application

![Flask Application](screenshots/06-flask-application.png)

### 18.7 Application Health Endpoint

![Health Endpoint](screenshots/06a-health-endpoint.png)

### 18.8 Customized Success Email

![Success Email](screenshots/07-success-email.png)

### 18.9 Intentional Pipeline Failure

![Failed Pipeline](screenshots/08-pipeline-failure.png)

### 18.10 Customized Failure Email

![Failure Email](screenshots/09-failure-email.png)

### 18.11 Intentional Pytest Failure

![Pytest Failure](screenshots/10-pytest-failure.png)

### 18.12 Pipeline Restored Successfully

![Restored Pipeline](screenshots/11-pipeline-restored-success.png)

## 19. Triggering the Pipeline

The pipeline automatically executes whenever changes are
pushed to the main branch.

It can also be triggered manually:

1. Open the GitHub repository.
2. Navigate to Actions.
3. Select Flask CI/CD Pipeline.
4. Click Run workflow.
5. Select the main branch.
6. Start the workflow.

## 20. Security Practices

- GitHub OIDC provides temporary AWS credentials.
- Sensitive deployment configuration uses GitHub Secrets.
- IAM permissions restrict deployment access.
- AWS Systems Manager replaces SSH-based deployment.
- Test and application databases are isolated.
- Application input validation rejects invalid requests.
- MongoDB communicates through an internal Docker network.
- Environment files are excluded from Git and Docker builds.
- Application access should be restricted to authorized IPs.

## 21. Known Limitations and Future Improvements

This project is an educational CI/CD implementation.

Current limitations include:

- Automatic rollback is not implemented.
- Container replacement may cause brief downtime.
- Automated deployment expects an existing Flask container.
- Flask uses its development server.
- The application does not implement user authentication.
- Student deletion currently uses an HTTP GET route.
- The health endpoint provides basic liveness verification.
- Production-grade TLS and database authentication are not configured.
- The default Flask secret key is intended for development only.
- Automated tests verify application scenarios but do not
  report a measured code coverage percentage.

Future improvements:

- Gunicorn production application server.
- HTTPS using a reverse proxy or load balancer.
- Application authentication and CSRF protection.
- Secure database credentials and persistent storage.
- Automated deployment rollback.
- Blue-green or rolling deployment.
- Terraform-based infrastructure provisioning.
- Container vulnerability scanning.
- Prometheus and Grafana monitoring.

## 22. Final Validation Status

| Requirement | Status |
|---|---|
| Flask application | Verified |
| Dockerfile | Verified |
| Positive and negative tests | 13 passed |
| Amazon ECR image push | Verified |
| Git commit SHA image tagging | Verified |
| EC2 container replacement | Verified |
| Application health verification | Verified |
| Success email notification | Verified |
| Failure email notification | Verified |
| Automated test failure gate | Verified |
| GitHub Secrets management | Verified |
| AWS OIDC authentication | Verified |
| AWS Systems Manager deployment | Verified |

## 23. Author

**Akhil Kumar**

Postgraduate Program in Multi-Cloud Architecture and DevOps

Hero Vired

Project: Automated Flask CI/CD Pipeline on AWS

GitHub:
https://github.com/errajputakhil777-oss
