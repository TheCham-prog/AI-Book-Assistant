from services.rag import faiss_manager

results = faiss_manager.search(

    pdf_id=1,

    query="Explain loops",

    top_k=3

)

print()

print("Search Results")

print()

for item in results:

    print(item)