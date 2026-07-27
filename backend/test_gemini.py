import os
from dotenv import load_dotenv
from google import genai

# Load .env file
load_dotenv()

# Read API key
api_key = os.getenv("GOOGLE_API_KEY")

# Check if API key exists
if api_key is None:
    print("❌ GOOGLE_API_KEY not found in .env")
else:
    print("✅ API Key Loaded:")
    print(api_key[:10] + "...")   # Prints only first 10 characters

# Create Gemini client
client = genai.Client(api_key=api_key)

# Test Gemini
response = client.models.generate_content(
    model="gemini-flash-latest",
    contents="What is Artificial Intelligence?"
)

print(response.text)