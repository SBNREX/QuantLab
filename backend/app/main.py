from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.market import router as market_router
app = FastAPI(
    title="QuantLab API",
    description="Quantitative Research and Machine Learning Platform",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to QuantLab!",
        "status": "running"
    }

app.include_router(health_router)
app.include_router(market_router)