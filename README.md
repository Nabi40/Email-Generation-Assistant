# Email Generation Assistant

## Project Goal

This project builds an AI-powered Email Generation Assistant using FastAPI, Python, and a free Hugging Face model.

The assistant takes:

1. Intent
2. Key Facts
3. Tone

It generates a professional email using advanced prompt engineering.

## Advanced Prompting Technique

The project uses:

- Role-playing
- Few-shot prompting
- Structured output rules

The model is instructed to behave as a professional business email assistant. A sample email is provided before the actual task to guide style and structure.

## Setup

```bash
git clone your-repo-link
cd email-generation-assistant
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API Example
POST /generate-email

body: 
```
{
  "intent": "Follow up after meeting",
  "key_facts": [
    "Meeting was held yesterday",
    "Discussed website redesign",
    "Proposal will be sent by Friday"
  ],
  "tone": "formal"
}

```





