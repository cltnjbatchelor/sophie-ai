<<<<<<< HEAD
from fastapi import FastAPI
=======

from fastapi import FastAPI, HTTPException
from app.core.conversation import ConversationEngine
>>>>>>> development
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

conversation_engine = ConversationEngine(
    personality_engine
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
    
    try:
        return conversation_engine.process_message(
            message=request.message,
            mode=request.mode,
            conversation_id=request.conversation_id
        )
        
    except KeyError:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )
            
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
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
<<<<<<< HEAD
>>>>>>> development
=======

@app.get("/conversations")
def list_conversations():
    return conversation_engine.list_conversations()

@app.get("/conversation-stats")
def conversation_statistics():
    return conversation_engine.get_statistics()

@app.get("/conversations/{conversation_id}")
def get_conversation(conversation_id: str):
    
    try:
        return conversation_engine.get_conversation(
            conversation_id
        )
        
    except KeyError:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )
        
@app.get("/conversations/{conversation_id}/history")
def get_conversation_history(conversation_id: str):
    
    try:
        return conversation_engine.get_history(
            conversation_id
        )
        
    except KeyError:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )
        
@app.delete("/conversations/{conversation_id}")
def delete_conversation(conversation_id: str):
    try:
        conversation_engine.delete_conversation(conversation_id)

        return {
            "status": "deleted",
            "conversation_id": conversation_id
        }

    except KeyError:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )
>>>>>>> development
