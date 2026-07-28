from google import genai

from config import GOOGLE_API_KEY, GEMINI_MODEL
from utils.exceptions import AIServiceError

client = None


def get_client():
    global client

    if client is None:
        if not GOOGLE_API_KEY:
            raise AIServiceError(
                "Gemini",
                "GOOGLE_API_KEY is not configured."
            )

        client = genai.Client(api_key=GOOGLE_API_KEY)

    return client


def ask_gemini(prompt):
    try:
        response = get_client().models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        return response.text

    except Exception as e:
        raise AIServiceError(
            "Gemini",
            str(e)
        )