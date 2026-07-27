from services.chat_service import chat_service

prompt, citations = chat_service.build_prompt(

    pdf_id=1,

    question="Explain loops."

)

print()

print(prompt)

print()

print(chat_service.format_citations(citations))