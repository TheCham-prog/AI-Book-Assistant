from services.gemini_service import ask_gemini
from services.ollama_service import ask_ollama
from services.huggingface_service import ask_huggingface

from utils.helpers import format_ai_response


def ask_ai(prompt):

    # ---------------- Gemini ----------------

    try:

        print("Trying Gemini...")

        answer = ask_gemini(prompt)

        return format_ai_response(
            "Gemini",
            answer
        )

    except Exception as e:

        print("Gemini Failed:", e)

    # ---------------- Ollama ----------------

    try:

        print("Trying Ollama...")

        answer = ask_ollama(prompt)

        return format_ai_response(
            "Ollama",
            answer
        )

    except Exception as e:

        print("Ollama Failed:", e)

    # ---------------- Hugging Face ----------------

    try:

        print("Trying Hugging Face...")

        answer = ask_huggingface(prompt)

        return format_ai_response(
            "Hugging Face",
            answer
        )

    except Exception as e:

        print("Hugging Face Failed:", e)

    return {

        "provider": "None",

        "answer": "All AI providers failed.",

        "timestamp": ""

    }