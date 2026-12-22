from query import ask_question
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class QuestionRequest(BaseModel):
    question: str

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/ask")
def ask(request: QuestionRequest):
    result = ask_question(request.question)
    return result