import ollama

from config import OLLAMA_MODEL
from utils.exceptions import AIServiceError


def ask_ollama(prompt):

    try:

        response = ollama.chat(

            model=OLLAMA_MODEL,

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]

        )

        return response.message.content

    except Exception as e:

        raise AIServiceError(
            "Ollama",
            str(e)
        )