from services.rag import faiss_manager

context, citations = faiss_manager.get_context_for_llm(

    pdf_id=1,

    query="Explain loops"

)

print()

print("Context")

print(context)

print()

print("Citations")

print(citations)