from pydantic import BaseModel
from typing import List


class EmailRequest(BaseModel):
    intent: str
    key_facts: List[str]
    tone: str


class EmailResponse(BaseModel):
    email: str