from fastapi import FastAPI
from app.core.identity import (
    get_identity,
    greet,
    SOPHIE_VERSION
)
from app.core.personality import PersonalityEngine
from app.core.schemas import ChatRequest

from app.core.mission import get_mission

app = FastAPI(
    title="Sophie AI",
    version=SOPHIE_VERSION,
    description="Central AI Assistant"
)

personality_engine = PersonalityEngine()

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
<<<<<<< HEAD
    return get_mission()
=======
    return {
        "mission": "Help manage everyday life and coordinate the AI universe."
    }
    
@app.get("/personality")
def personality():
    return personality_engine.get_profile()

@app.get("/personality/traits")
def personality_traits():
    return personality_engine.get_traits()

@app.get("/personality/modes")
def personality_modes():
    return personality_engine.get_modes()

@app.get("/personality/rules")
def personality_rules():
    return personality_engine.get_rules()


@app.post("/chat")
def chat(request: ChatRequest):
    return personality_engine.respond(
        message=request.message,
        mode=request.mode
    )
    
@app.get("/personality/backstory")
def personality_backstory():
    return {
        "backstory": personality_engine.get_profile()["backstory"]
    }["backstory"]

@app.get("/personality/values")
def personality_values():
    return personality_engine.get_profile()["values"]   

@app.get("/personality/interests")
def personality_interests():
    return {
        "interests": personality_engine.get_profile()["interests"]
    }
    
@app.get("/personality/expressions")
def personality_expressions():
    return personality_engine.get_expressions()
>>>>>>> development
