from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import os

from database import db

# =====================================================
# Configuration
# =====================================================

from config import (
    SQLALCHEMY_DATABASE_URI,
    SQLALCHEMY_TRACK_MODIFICATIONS,
    UPLOAD_FOLDER
)

# =====================================================
# Models
# =====================================================

from models import (
    User,
    Book,
    SearchHistory,
    Favorite,
    PDF,
    PDFChunk,
    ReadingProgress,
    Note,
    Highlight,
    History
)

# =====================================================
# Blueprints
# =====================================================

from routes.auth import auth
from routes.books import books
from routes.pdf import pdf
from routes.summarize import summarize
from routes.chatbot import chatbot_bp
from routes.recommendation import recommendation
from routes.reading import reading
from routes.notes import notes
from routes.highlights import highlights
from routes.favourites import favourites
from routes.history import history
from routes.search_history import search_history
from routes.dashboard import dashboard
from routes.profile import profile
from routes.forgot_password import forgot_password

# =====================================================
# RAG Search
# =====================================================

from services.rag import search_pdf

# =====================================================
# Flask App
# =====================================================

app = Flask(__name__)

# =====================================================
# Config
# =====================================================

app.config["SQLALCHEMY_DATABASE_URI"] = SQLALCHEMY_DATABASE_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = SQLALCHEMY_TRACK_MODIFICATIONS
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

CORS(app)

os.makedirs(
    app.config["UPLOAD_FOLDER"],
    exist_ok=True
)

# =====================================================
# Database
# =====================================================

db.init_app(app)

with app.app_context():

    db.create_all()

    print("✅ Database Created Successfully")
    print(app.config["SQLALCHEMY_DATABASE_URI"])

# =====================================================
# Register Blueprints
# =====================================================

app.register_blueprint(auth)
app.register_blueprint(books)
app.register_blueprint(pdf)
app.register_blueprint(summarize)
app.register_blueprint(chatbot_bp)
app.register_blueprint(recommendation)
app.register_blueprint(reading)
app.register_blueprint(notes)
app.register_blueprint(highlights)
app.register_blueprint(favourites)
app.register_blueprint(history)
app.register_blueprint(search_history)
app.register_blueprint(dashboard)
app.register_blueprint(profile)
app.register_blueprint(forgot_password)

# =====================================================
# Home
# =====================================================

@app.route("/")
def home():

    return jsonify({

        "success": True,

        "message": "🚀 AI Book Assistant Backend Running"

    })

#---------------------------
# Upload profile image
#-----------------------------

UPLOAD_FOLDER = "uploads"

PROFILE_FOLDER = os.path.join(
    UPLOAD_FOLDER,
    "profile"
)

os.makedirs(PROFILE_FOLDER, exist_ok=True)

app.config["PROFILE_FOLDER"] = PROFILE_FOLDER

@app.route(
    "/uploads/profile/<filename>"
)

def profile_image(filename):

    return send_from_directory(

        app.config["PROFILE_FOLDER"],

        filename

    )

# =====================================================
# Database Test
# =====================================================

@app.route("/test/database")
def test_database():

    pdfs = PDF.query.all()

    chunks = PDFChunk.query.all()

    return jsonify({

        "database": "Connected",

        "database_uri": app.config["SQLALCHEMY_DATABASE_URI"],

        "total_pdfs": len(pdfs),

        "total_chunks": len(chunks),

        "pdfs": [

            {

                "id": pdf.id,

                "title": pdf.title,

                "filename": pdf.filename,

                "pages": pdf.pages,

                "total_chunks": pdf.total_chunks,

                "upload_status": pdf.upload_status,

                "embedding_status": pdf.embedding_status

            }

            for pdf in pdfs

        ]

    })

# =====================================================
# View PDFs
# =====================================================

@app.route("/test/pdfs")
def test_pdfs():

    pdfs = PDF.query.all()

    return jsonify([

        {

            "id": pdf.id,

            "title": pdf.title,

            "status": pdf.upload_status

        }

        for pdf in pdfs

    ])

# =====================================================
# View Chunks
# =====================================================

@app.route("/test/chunks")
def test_chunks():

    chunks = PDFChunk.query.all()

    return jsonify({

        "total_chunks": len(chunks),

        "chunks": [

            {

                "id": chunk.id,

                "pdf_id": chunk.pdf_id,

                "page_number": chunk.page_number,

                "chunk_number": chunk.chunk_number,

                "text": chunk.chunk_text[:200]

            }

            for chunk in chunks

        ]

    })

# =====================================================
# Test FAISS Search
# =====================================================

@app.route("/test/search")
def test_search():

    results = search_pdf(

        pdf_id=3,

        query="physics",

        top_k=5

    )

    return jsonify({

        "results": results

    })

# =====================================================
# Serve Uploaded PDFs
# =====================================================

@app.route("/uploads/<filename>")
def uploaded_file(filename):

    return send_from_directory(

        app.config["UPLOAD_FOLDER"],

        filename

    )

# =====================================================
# Run
# =====================================================

if __name__ == "__main__":

    app.run(

        host="127.0.0.1",

        port=5000,

        debug=True

    )