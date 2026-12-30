from fastapi import FastAPI

app = FastAPI(
    title="AI Log Analyzer",
    description="An AI-powered application for analyzing application logs.",
    version="1.0.0"
)

# Root endpoint
@app.get("/")
def root():
    return {
        "message": "AI Log Analyzer API"
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {
    "status": "healthy",
    "service": "log-analyzer"
}
    