from services.ai_service import ask_ai


# ==========================================================
# Book Summary
# ==========================================================

def summarize_book(text):

    prompt = f"""
You are an expert book summarizer.

Summarize the following book in simple language.

Rules:
- Write a clear paragraph summary.
- Include the main topic and key ideas.
- Keep the language easy to understand.
- Do not use bullet points unless necessary.

Book:

{text}
"""

    return ask_ai(prompt)


# ==========================================================
# Page Summary
# ==========================================================

def summarize_page(page_text):

    prompt = f"""
You are an expert book summarizer.

Summarize the following page in simple language.

Rules:
- Explain the important concepts.
- Write in paragraph form.
- Keep the summary concise.

Page:

{page_text}
"""

    return ask_ai(prompt)


# ==========================================================
# Chapter Summary
# ==========================================================

def summarize_chapter(chapter_text):

    prompt = f"""
You are an expert book summarizer.

Summarize the following chapter in simple language.

Rules:
- Explain the chapter in paragraph form.
- Mention the important concepts.
- Use simple English.
- Keep the summary concise.

Chapter:

{chapter_text}
"""

    return ask_ai(prompt)