import os
from fastapi import FastAPI
from dotenv import load_dotenv

from app.schemas import EmailRequest, EmailResponse
from app.prompts import advanced_prompt
from app.model_service import HuggingFaceEmailModel

load_dotenv()

app = FastAPI(title="Email Generation Assistant")

model = HuggingFaceEmailModel(
    model_name=os.getenv("MODEL_A", "google/flan-t5-base")
)


@app.get("/")
def home():
    return {"message": "Email Generation Assistant is running"}


@app.post("/generate-email", response_model=EmailResponse)
def generate_email(request: EmailRequest):
    prompt = advanced_prompt(
        intent=request.intent,
        facts=request.key_facts,
        tone=request.tone
    )

    email = model.generate(prompt)

    return EmailResponse(email=email)