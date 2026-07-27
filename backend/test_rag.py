from services.rag import build_faiss_index
from services.rag import search_index

chunks = [

    "Python is a programming language.",

    "Loops repeat instructions.",

    "Functions return values.",

    "Inheritance is an OOP concept."

]

build_faiss_index(

    pdf_id=1,

    chunks=chunks

)

print("Index Created")

ids, scores = search_index(

    pdf_id=1,

    query="Explain loops"

)

print()

print("Indexes")

print(ids)

print()

print("Scores")

print(scores)