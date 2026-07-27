"""
Professional Chat Service
-------------------------

Handles:

✓ Chat History
✓ Conversation Memory
✓ RAG Integration
✓ AI Prompt Building
✓ AI Response
✓ Citations
"""

from datetime import datetime

from services.rag import search_pdf_context
from services.ai_service import ask_ai


# ==========================================================
# Chat Service Class
# ==========================================================

class ChatService:

    def __init__(self):

        self.history = []
        self.max_history = 10

    # ======================================================
    # Clear History
    # ======================================================

    def clear_history(self):

        self.history = []

    # ======================================================
    # Add Message
    # ======================================================

    def add_message(self, role, message):

        self.history.append({

            "role": role,

            "message": message,

            "time": datetime.now().strftime("%H:%M:%S")

        })

        if len(self.history) > self.max_history:

            self.history = self.history[-self.max_history:]

    # ======================================================
    # Get History
    # ======================================================

    def get_history(self):

        return self.history

    # ======================================================
    # Conversation Text
    # ======================================================

    def conversation_text(self):

        text = ""

        for msg in self.history:

            text += f"{msg['role']}: {msg['message']}\n"

        return text

    # ======================================================
    # Retrieve Context From FAISS
    # ======================================================

    def retrieve_context(self, pdf_id, question):

        context, citations = search_pdf_context(

            pdf_id,

            question

        )

        return context, citations

    # ======================================================
    # Build Prompt
    # ======================================================

    def build_prompt(self, pdf_id, question):

        context, citations = self.retrieve_context(

            pdf_id,

            question

        )

        history = self.conversation_text()

        prompt = f"""
You are an intelligent AI Book Assistant.

Answer ONLY using the provided PDF context.

If the answer is not available inside the PDF, reply:

"I couldn't find this information in the uploaded PDF."

------------------------------------------
Conversation History
------------------------------------------

{history}

------------------------------------------
Relevant PDF Context
------------------------------------------

{context}

------------------------------------------
Question
------------------------------------------

{question}

Instructions:

1. Give a detailed answer.
2. Use ONLY the PDF context.
3. Never invent information.
4. Mention important facts clearly.
"""

        return prompt, citations

    # ======================================================
    # Format Citations
    # ======================================================

    def format_citations(self, citations):

        if not citations:

            return "No citations."

        text = "Sources:\n"

        pages = []

        for item in citations:

            if item["page_number"] not in pages:

                pages.append(item["page_number"])

        pages.sort()

        for page in pages:

            text += f"• Page {page}\n"

        return text


# ==========================================================
# Global Chat Service Object
# ==========================================================

chat_service = ChatService()


# ==========================================================
# Chat With PDF (Main RAG Function)
# ==========================================================

def chat_with_pdf(pdf_id, question):
    """
    Complete RAG Workflow

    1. Retrieve relevant chunks from FAISS
    2. Build prompt
    3. Send prompt to AI
    4. Return answer + citations
    """

    # Save user message
    chat_service.add_message("User", question)

    # Retrieve context
    prompt, citations = chat_service.build_prompt(

        pdf_id,

        question

    )

    # If no context found
    if prompt.strip() == "" or len(citations) == 0:

        return {

            "provider": "RAG",

            "answer": "I couldn't find this information in the uploaded PDF.",

            "citations": [],

            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        }

    # Ask AI
    result = ask_ai(prompt)

    # Save AI response
    chat_service.add_message(

        "Assistant",

        result["answer"]

    )

    return {

        "provider": result["provider"],

        "answer": result["answer"],

        "citations": citations,

        "timestamp": result["timestamp"]

    }