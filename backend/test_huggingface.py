from services.huggingface_service import ask_huggingface

print("=" * 50)
print("Hugging Face Test")
print("=" * 50)

response = ask_huggingface(
    "What is Artificial Intelligence?"
)

print(response)