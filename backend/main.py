
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from uuid import uuid4

from backend.chatbot import generate_response
from backend.database import (
    initialize_database,
    save_message,
    get_messages,
    delete_conversation,
    get_all_conversations,
    get_conversation_messages
)

app = FastAPI(title="ContextAI API")

# Create database tables if they do not exist
initialize_database()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str
    conversation_id: str | None = None


class ChatResponse(BaseModel):
    reply: str
    conversation_id: str


@app.get("/")
def home():
    return {
        "message": "Welcome to ContextAI API",
        "status": "running"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    conversation_id = request.conversation_id or str(uuid4())

    try:
        # Retrieve previous messages from SQLite
        history = get_messages(conversation_id)

        # Use only the latest 10 messages as model context
        recent_history = history[-10:]

        reply = generate_response(
            recent_history,
            request.message
        )

        # Save both messages permanently
        save_message(
            conversation_id,
            "user",
            request.message
        )

        save_message(
            conversation_id,
            "assistant",
            reply
        )

        return ChatResponse(
            reply=reply,
            conversation_id=conversation_id
        )

    except Exception as error:
        print("Chat error:", error)

        raise HTTPException(
            status_code=502,
            detail="ContextAI could not generate a response. Please try again."
        )


@app.delete("/chat/{conversation_id}")
def delete_chat(conversation_id: str):

    delete_conversation(conversation_id)

    return {
        "message": "Conversation history deleted successfully."
    }


@app.get("/conversations")
def list_conversations():
    return get_all_conversations()


@app.get("/conversations/{conversation_id}/messages")
def list_messages(conversation_id: str):

    messages = get_conversation_messages(conversation_id)

    return {
        "conversation_id": conversation_id,
        "messages": messages
    }
