import os
from huggingface_hub import InferenceClient

from config import HF_TOKEN, HF_MODEL
from utils.exceptions import AIServiceError

client = InferenceClient(
    provider="hf-inference",
    api_key=HF_TOKEN
)

def ask_huggingface(prompt):
    try:
        completion = client.chat.completions.create(
            model=HF_MODEL,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return completion.choices[0].message.content

    except Exception as e:
        raise AIServiceError(
            "HuggingFace",
            str(e)
        )