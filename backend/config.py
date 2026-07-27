import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ----------------------------
# Base Directory
# ----------------------------

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# ----------------------------
# Flask
# ----------------------------

SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "my-secret-key"
)

# ----------------------------
# Database
# ----------------------------

SQLALCHEMY_DATABASE_URI = (
    "sqlite:///" +
    os.path.join(BASE_DIR, "database.db")
)

SQLALCHEMY_TRACK_MODIFICATIONS = False

# ----------------------------
# Upload Folder
# ----------------------------

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

# ----------------------------
# Gemini
# ----------------------------

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-flash-latest"
)

# ----------------------------
# Hugging Face
# ----------------------------

HF_TOKEN = os.getenv("HF_TOKEN")

HF_MODEL = os.getenv(
    "HF_MODEL",
    "meta-llama/Llama-3.1-8B-Instruct"
)

# ----------------------------
# Ollama
# ----------------------------

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "llama3.2:3b"
)