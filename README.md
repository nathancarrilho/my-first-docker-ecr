# My First Docker + Amazon ECR

## 📚 Related Article

📝 [From Local Docker to Amazon ECR: A Hands-on Beginner's Guide](https://builder.aws.com/content/3NQF6gSHRdXdYNq7fELt4H5E1WU/from-docker-to-amazon-ecr-understanding-the-journey-of-a-containerized-application)

**From your local machine to AWS!**

Learn the fundamentals of Docker and Amazon Elastic Container Registry (Amazon ECR) through this hands-on project.

This repository contains a ready-to-use FastAPI application. You don't need to write any application code. Simply clone the repository, build the Docker image, run it locally, and push it to your own Amazon ECR repository.

## What you'll learn

- Understand the basics of Docker and container images.
- Build a Docker image using an existing Dockerfile.
- Run a container locally.
- Create a private Amazon ECR repository.
- Authenticate Docker with Amazon ECR.
- Tag and push a container image to AWS.

## Project structure

```text
my-first-docker-ecr/
├── app/
│   └── main.py
├── tests/
│   └── test_app.py
├── .dockerignore
├── Dockerfile
├── requirements.txt
└── README.md
```

## Prerequisites

- Git
- Docker Desktop or another working Docker Engine
- AWS CLI
- An AWS account
- Appropriate IAM permissions for Amazon ECR

Verify your installations:

```bash
git --version
docker --version
aws --version
```

Make sure Docker is running:

```bash
docker version
```

Verify your AWS identity:

```bash
aws sts get-caller-identity
```

## 1. Clone the repository

```bash
git clone https://github.com/nathancarrilho/my-first-docker-ecr.git

cd my-first-docker-ecr
```


## 2. Build the Docker image

```bash
docker build -t my-first-docker-ecr .
```

Verify the image:

```bash
docker images
```

## 3. Run the container locally

```bash
docker run -d -p 8000:8000 --name docker-ecr-demo my-first-docker-ecr
```

Verify that it is running:

```bash
docker ps
```

Open the application:

- API: http://localhost:8000
- API documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/health

To remove the container after testing:

```bash
docker rm -f docker-ecr-demo
```

## 4. Create an Amazon ECR repository

This example uses the `eu-west-1` Region.

```bash
aws ecr create-repository --repository-name my-first-docker-ecr --region eu-west-1
```


## 5. Authenticate Docker with Amazon ECR

Replace `ACCOUNT_ID` with your AWS account ID:

```bash
aws ecr get-login-password --region eu-west-1 | docker login --username AWS --password-stdin ACCOUNT_ID.dkr.ecr.eu-west-1.amazonaws.com
```

Expected output:

```text
Login Succeeded
```

## 6. Tag the Docker image

```bash
docker tag my-first-docker-ecr:latest ACCOUNT_ID.dkr.ecr.eu-west-1.amazonaws.com/my-first-docker-ecr:v1
```

## 7. Push the image to Amazon ECR

```bash
docker push ACCOUNT_ID.dkr.ecr.eu-west-1.amazonaws.com/my-first-docker-ecr:v1
```

After the push completes, open the Amazon ECR console and verify that the image appears in your repository.

## Troubleshooting

**Docker cannot connect to the Docker Engine**

Make sure Docker Desktop is running and wait until the Docker Engine has started. Verify with `docker version`.

**The container name is already in use**

Remove the previous container:

```bash
docker rm -f docker-ecr-demo
```

**Amazon ECR authentication fails**

Verify your AWS credentials, Region, account ID, and IAM permissions.

**The image push is denied**

Check that your IAM identity has the required ECR upload permissions and that you authenticated against the correct registry.

## Cleanup

Remove the local container:

```bash
docker rm -f docker-ecr-demo
```

Remove the local image:

```bash
docker rmi my-first-docker-ecr
```

To permanently delete the ECR repository and its images:

```bash
aws ecr delete-repository --repository-name my-first-docker-ecr --region eu-west-1 --force
```

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

## Contributing

Suggestions and contributions are welcome. Feel free to open an issue or submit a pull request.

---

**Important:** Never commit AWS credentials, access keys, passwords, or other secrets to this repository. AWS usage may incur charges.
