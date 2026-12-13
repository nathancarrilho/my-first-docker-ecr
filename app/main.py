from fastapi import FastAPI

app = FastAPI(
    title="My First Docker Image in ECR",
    description="A simple application to demonstrate Docker and Amazon ECR.",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Hello from Docker and Amazon ECR!",
        "status": "running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}