from datetime import datetime


def current_time():

    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


def clean_text(text):

    if not text:
        return ""

    return text.strip()


def format_ai_response(provider, answer):

    return {

        "provider": provider,

        "answer": answer,

        "timestamp": current_time()

    }