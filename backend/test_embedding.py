from services.embedding import (
    create_embedding,
    create_embeddings,
    get_dimension
)

print("Dimension :")

print(get_dimension())

print()

embedding = create_embedding(

    "Python is a programming language."

)

print("Single Embedding Shape :")

print(embedding.shape)

print()

chunks = [

"Python",

"Loops",

"Functions"

]

embeddings = create_embeddings(chunks)

print("Multiple Embeddings Shape :")

print(embeddings.shape)