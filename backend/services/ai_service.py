from services.gemini_service import ask_gemini
from services.huggingface_service import ask_huggingface
from services.ollama_service import ask_ollama


def ask_ai(prompt):
    """
    AI Priority

    1. Gemini
    2. HuggingFace
    3. Ollama
    """

    try:
        return ask_gemini(prompt)

    except Exception as e:

        print("Gemini failed:", e)

    try:
        return ask_huggingface(prompt)

    except Exception as e:

        print("HuggingFace failed:", e)

    try:
        return ask_ollama(prompt)

    except Exception as e:

        print("Ollama failed:", e)

    return "All AI providers are unavailable."