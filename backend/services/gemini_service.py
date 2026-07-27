from google import genai

from config import GOOGLE_API_KEY, GEMINI_MODEL

from utils.exceptions import AIServiceError

client = genai.Client(api_key=GOOGLE_API_KEY)


def ask_gemini(prompt):

    try:

        response = client.models.generate_content(

            model=GEMINI_MODEL,

            contents=prompt

        )

        return response.text

    except Exception as e:

        raise AIServiceError(

            "Gemini",

            str(e)

        )