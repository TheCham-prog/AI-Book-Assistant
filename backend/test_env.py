import os
from dotenv import load_dotenv

load_dotenv()

print("Google Key:", os.getenv("GOOGLE_API_KEY"))
print("HF Token:", os.getenv("HF_TOKEN"))
print("Ollama Model:", os.getenv("OLLAMA_MODEL"))