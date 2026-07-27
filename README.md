# 📚 AI Book Assistant

> An AI-powered web application for searching books, uploading PDFs, generating summaries, chatting with documents, taking notes, highlighting text, tracking reading progress, and managing favourites.

---

## 🚀 Features

### 📖 Book Search
- Search books using Google Books API
- Open Library API integration
- View book details
- Save favourite books

### 📄 PDF Management
- Upload PDF files
- View PDFs online
- Download PDFs
- Store uploaded files

### 🤖 AI Features
- Book Summary
- Page Summary
- Chapter Summary
- Chat with uploaded PDF
- Retrieval-Augmented Generation (RAG)

### 📝 Study Tools
- Personal Notes
- Text Highlights
- Reading Progress Tracker
- Reading History

### 👤 User Management
- Register
- Login
- Forgot Password
- User Profile
- Profile Picture Upload
- Settings

### ⭐ Additional Features
- Dashboard
- Favourite Books
- Responsive UI
- Loading Spinner
- Toast Notifications

---

# 🛠 Technologies Used

## Frontend
- HTML5
- CSS3
- JavaScript
- Fetch API

## Backend
- Python
- Flask
- Flask SQLAlchemy
- Flask CORS
- Flask Bcrypt

## Database
- SQLite

## AI Technologies
- Ollama
- Hugging Face
- FAISS
- Sentence Transformers

## APIs
- Google Books API
- Open Library API

---

# 📂 Project Structure

```
AI-Book-Assistant/
│
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── models.py
│   ├── database.py
│   ├── routes/
│   ├── services/
│   ├── uploads/
│   └── requirements.txt
│
├── frontend/
│   ├── css/
│   ├── js/
│   ├── images/
│   ├── components/
│   ├── index.html
│   ├── dashboard.html
│   ├── upload.html
│   ├── search.html
│   ├── summary.html
│   ├── chat.html
│   ├── profile.html
│   └── ...
│
└── README.md
```

---

# ⚙ Installation

## 1. Clone Repository

```bash
git clone https://github.com/yourusername/AI-Book-Assistant.git
```

or download ZIP from GitHub.

---

## 2. Open Backend

```bash
cd backend
```

---

## 3. Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4. Install Requirements

```bash
pip install -r requirements.txt
```

---

## 5. Install Ollama

Download:

https://ollama.com

Run

```bash
ollama pull llama3.2
```

Start

```bash
ollama serve
```

---

## 6. Configure Hugging Face

Create a `.env` file

```
HF_TOKEN=YOUR_HUGGINGFACE_TOKEN
```

---

## 7. Run Flask

```bash
python app.py
```

Backend runs at

```
http://127.0.0.1:5000
```

---

## 8. Run Frontend

Open

```
frontend/index.html
```

or use

```
VS Code Live Server
```

---

# 🗄 Database

SQLite stores

- Users
- Books
- PDFs
- Notes
- Highlights
- Reading Progress
- History
- Favourite Books

---

# 🤖 AI Workflow

```
User Uploads PDF
        │
        ▼
Extract Text
        │
        ▼
Split into Chunks
        │
        ▼
Generate Embeddings
        │
        ▼
Store in FAISS
        │
        ▼
User Question
        │
        ▼
Relevant Chunks Retrieved
        │
        ▼
Ollama / Hugging Face
        │
        ▼
AI Response
```

---

# 📚 APIs Used

### Google Books API

Search books

### Open Library API

Alternative book search

### Ollama

Local LLM inference

### Hugging Face

Embeddings and AI models

---

# 📸 Screenshots

Add screenshots here

- Home Page
- Dashboard
- Search Books
- Upload PDF
- AI Summary
- Chat with PDF
- Notes
- Highlights
- Reading Progress
- Profile

---

# 🔮 Future Enhancements

- Voice Assistant
- OCR Support
- Dark Mode
- Multi-language Translation
- PDF Annotation
- Cloud Storage
- Mobile Application
- Admin Dashboard

---

# 📄 License

This project is developed for educational and academic purposes.

---

# ⭐ Acknowledgements

- Flask
- SQLite
- Hugging Face
- Ollama
- Google Books API
- Open Library API
- FAISS
- Sentence Transformers
- Python Community

---

# ❤️ Thank You

If you like this project, don't forget to ⭐ the repository.