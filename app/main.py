from fastapi import FastAPI
from app.core.identity import (
    get_identity,
    greet,
    SOPHIE_VERSION
)

from app.core.mission import get_mission

app = FastAPI(
    title="Sophie AI",
    version=SOPHIE_VERSION,
    description="Central AI Assistant"
)

@app.get("/")
def home():
    return {
        "assistant": "Sophie",
        "message": greet()
    }

@app.get("/identity")
def identity():
    return get_identity()

@app.get("/health")
def health():
    return {
        "service": "Sophie AI",
        "status": "online"
    }

@app.get("/version")
def version():
    return {
        "version": SOPHIE_VERSION
    }
    
@app.get("/mission")
def mission():
    return get_mission()