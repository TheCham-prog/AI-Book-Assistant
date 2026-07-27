from services.rag import faiss_manager

chunks = [

    {
        "chunk_number":1,
        "page_number":1,
        "text":"Python is a programming language."
    },

    {
        "chunk_number":2,
        "page_number":1,
        "text":"Functions return values."
    },

    {
        "chunk_number":3,
        "page_number":2,
        "text":"Loops repeat statements."
    }

]

faiss_manager.build_index(

    pdf_id=1,

    chunks=chunks

)

print("Index Created Successfully")

print()

print(

    "Index Exists :",

    faiss_manager.index_exists(1)

)