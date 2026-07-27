from database import db
from datetime import datetime
import uuid

# =====================================================
# User Table
# =====================================================

class User(db.Model):

    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )

    profile_image = db.Column(
        db.String(255),
        default="default.png"
    )

    favorites = db.relationship(
        "Favorite",
        backref="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    notes = db.relationship(
       "Note",
        backref="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    highlights = db.relationship(
        "Highlight",
        backref="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    history = db.relationship(
        "History",
        backref="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    reading_progress = db.relationship(
        "ReadingProgress",
        backref="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    pdfs = db.relationship(
        "PDF",
        backref="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):
        return f"<User {self.email}>"


# =====================================================
# Books
# =====================================================

class Book(db.Model):

    __tablename__ = "books"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    google_id = db.Column(
        db.String(100),
        unique=True
    )

    title = db.Column(
        db.String(300),
        nullable=False
    )

    authors = db.Column(
        db.String(300)
    )

    publisher = db.Column(
        db.String(200)
    )

    published_date = db.Column(
        db.String(50)
    )

    description = db.Column(
        db.Text
    )

    thumbnail = db.Column(
        db.String(500)
    )

    preview = db.Column(
        db.String(500)
    )

    rating = db.Column(
        db.Float
    )

    pages = db.Column(
        db.Integer
    )

    categories = db.Column(
        db.String(300)
    )

    isbn = db.Column(
        db.String(30)
    )

    source = db.Column(
        db.String(50),
        default="Google Books"
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):
        return f"<Book {self.title}>"


# =====================================================
# Search History
# =====================================================

class SearchHistory(db.Model):

    __tablename__ = "search_history"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    keyword = db.Column(
        db.String(200),
        nullable=False
    )

    searched_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

# =====================================================
# Uploaded PDFs
# =====================================================

class PDF(db.Model):

    __tablename__ = "pdfs"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    uuid = db.Column(
        db.String(36),
        unique=True,
        default=lambda: str(uuid.uuid4())
    )

    title = db.Column(
        db.String(255)
    )

    filename = db.Column(
        db.String(255),
        nullable=False
    )

    filepath = db.Column(
        db.String(500),
        nullable=False
    )

    file_size = db.Column(
        db.Integer,
        default=0
    )

    pages = db.Column(
        db.Integer,
        default=0
    )

    extracted_text = db.Column(
        db.Text
    )

    total_chunks = db.Column(
        db.Integer,
        default=0
    )

    upload_status = db.Column(
        db.String(30),
        default="uploaded"
    )
    # uploaded
    # processing
    # completed
    # failed

    embedding_status = db.Column(
        db.String(30),
        default="pending"
    )
    # pending
    # indexed
    # failed

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    chunks = db.relationship(
        "PDFChunk",
        backref="pdf",
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<PDF {self.filename}>"


# =====================================================
# PDF Chunks
# =====================================================

class PDFChunk(db.Model):

    __tablename__ = "pdf_chunks"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    pdf_id = db.Column(
        db.Integer,
        db.ForeignKey("pdfs.id"),
        nullable=False
    )

    page_number = db.Column(
        db.Integer,
        nullable=False
    )

    chunk_number = db.Column(
        db.Integer,
        nullable=False
    )

    chunk_text = db.Column(
        db.Text,
        nullable=False
    )

    embedding_created = db.Column(
        db.Boolean,
        default=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):
        return (
            f"<Chunk PDF={self.pdf_id} "
            f"Page={self.page_number} "
            f"Chunk={self.chunk_number}>"
        )


# =====================================================
# Reading Progress
# =====================================================

class ReadingProgress(db.Model):

    __tablename__ = "reading_progress"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
    db.Integer,
    db.ForeignKey("users.id"),
    nullable=False
    )

    pdf_id = db.Column(
        db.Integer,
        db.ForeignKey("pdfs.id"),
        nullable=False
    )

    current_page = db.Column(
        db.Integer,
        default=1
    )

    total_pages = db.Column(
        db.Integer,
        default=0
    )

    percentage = db.Column(
        db.Float,
        default=0
    )

    last_read = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    def __repr__(self):
        return (f"<ReadingProgress PDF={self.pdf_id}>"
        f"Page={self.current_page}>")


# =====================================================
# Notes
# =====================================================

class Note(db.Model):

    __tablename__ = "notes"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
    db.Integer,
    db.ForeignKey("users.id"),
    nullable=False
    )

    pdf_id = db.Column(
        db.Integer,
        db.ForeignKey("pdfs.id"),
        nullable=False
    )

    page_number = db.Column(
        db.Integer,
        nullable=False
    )

    note = db.Column(
        db.Text,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    def __repr__(self):
        return f"<Note PDF={self.pdf_id} Page={self.page_number}>"


# =====================================================
# Highlights
# =====================================================


class Highlight(db.Model):

    __tablename__ = "highlights"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
    db.Integer,
    db.ForeignKey("users.id"),
    nullable=False
    )

    pdf_id = db.Column(
        db.Integer,
        db.ForeignKey("pdfs.id"),
        nullable=False
    )

    page_number = db.Column(
        db.Integer,
        nullable=False
    )

    selected_text = db.Column(
        db.Text,
        nullable=False
    )

    color = db.Column(
        db.String(30),
        default="yellow"
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    def __repr__(self):
        return (
            f"<Highlight PDF={self.pdf_id} "
            f"Page={self.page_number}>"
        )

# =====================================================
# Favorites
# =====================================================

class Favorite(db.Model):

    __tablename__ = "favorites"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
    db.Integer,
    db.ForeignKey("users.id"),
    nullable=False
    )

    book_id = db.Column(
        db.String(100),
        nullable=False
    )

    title = db.Column(
        db.String(300),
        nullable=False
    )

    authors = db.Column(
        db.String(300)
    )

    thumbnail = db.Column(
        db.String(500)
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):
        return f"<Favorite {self.title}>"

# =====================================================
# History
# =====================================================

class History(db.Model):

    __tablename__ = "history"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
    db.Integer,
    db.ForeignKey("users.id"),
    nullable=False
    )

    activity = db.Column(
        db.String(100),
        nullable=False
    )
    # Search Book
    # Open PDF
    # Read PDF

    title = db.Column(
        db.String(300),
        nullable=False
    )

    pdf_id = db.Column(
        db.Integer,
        nullable=True
    )

    page_number = db.Column(
        db.Integer,
        default=0
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):
        return f"<History {self.activity}>"