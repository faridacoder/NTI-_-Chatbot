# main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
COHERE_API_KEY = os.getenv("COHERE_API_KEY")

# FastAPI setup
app = FastAPI(title="Cohere Chatbot API with LangChain", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Input schema
class ChatRequest(BaseModel):
    message: str

# Configure Cohere via LangChain
chat_model = ChatOpenAI(
    model="command-xlarge-nightly",
    openai_api_key=COHERE_API_KEY,
    openai_api_base="https://api.cohere.ai"
)

@app.get("/")
def root():
    return {"message": "Cohere Chatbot API with LangChain running 🚀"}

@app.post("/chat")
def chat(req: ChatRequest):
    user_msg = req.message
    # Call Cohere via LangChain
    response = chat_model([HumanMessage(content=user_msg)])
    bot_reply = response.content

    print("DEBUG: user_msg =", user_msg, "| bot_reply =", bot_reply)
    return {"response": bot_reply, "source": "Cohere"}
 

