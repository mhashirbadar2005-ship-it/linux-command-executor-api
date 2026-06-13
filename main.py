from fastapi import FastAPI
from api_routes import system

app = FastAPI(
    title="Linux Command Executor API",
    description="A secure API to monitor basic Linux system metrics.",
    version="1.0.0"
)

@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "healthy"}

app.include_router(system.router)