import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv()


class HuggingFaceEmailModel:
    def __init__(self, model_name: str):
        self.model_name = model_name
        self.client = InferenceClient(
            model=model_name,
            token=os.getenv("HF_TOKEN")
        )

    def generate(self, prompt: str) -> str:
        response = self.client.text_generation(
            prompt,
            max_new_tokens=350,
            temperature=0.7,
            do_sample=True,
            return_full_text=False
        )

        return response.strip()