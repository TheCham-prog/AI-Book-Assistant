import ollama

response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": "Summarize: Artificial Intelligence is the simulation of human intelligence."
        }
    ]
)

print(response)
