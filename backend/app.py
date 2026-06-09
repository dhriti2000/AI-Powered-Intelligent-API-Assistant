from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from rag import search_docs
from gemini_service import generate_answer

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Question(BaseModel):
    question: str

@app.get("/")
def home():
    return {
        "message": "AI API Assistant Running"
    }

@app.post("/ask")
def ask(data: Question):

    context = search_docs(
        data.question
    )

    answer = generate_answer(
        context,
        data.question
    )

    return {
        "answer": answer
    }