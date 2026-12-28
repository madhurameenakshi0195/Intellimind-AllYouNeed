
from fastapi import FastAPI

app = FastAPI(
    title="IntelliMind AI Service",
    description="AI-powered knowledge and research assistant",
    version="0.1.0"
)

@app.get("/health")
def health_check():
    return {
        "status": "UP",
        "service": "intellimind-ai"
    }