from flask import Blueprint
from flask import jsonify

from models import (
    Book,
    PDF,
    PDFChunk,
    Favorite,
    Note,
    Highlight,
    ReadingProgress,
    History
)


dashboard = Blueprint(
    "dashboard",
    __name__
)


# =====================================================
# Dashboard
# GET /dashboard
# =====================================================

@dashboard.route(
    "/dashboard",
    methods=["GET"]
)
def get_dashboard():

    try:

        total_books = Book.query.count()

        total_pdfs = PDF.query.count()

        total_chunks = PDFChunk.query.count()

        total_favourites = Favorite.query.count()

        total_notes = Note.query.count()

        total_highlights = Highlight.query.count()

        reading = ReadingProgress.query.all()

        recent_history = History.query.order_by(
            History.created_at.desc()
        ).limit(10).all()

        progress = []

        for item in reading:

            progress.append({

                "pdf_id": item.pdf_id,

                "current_page": item.current_page,

                "total_pages": item.total_pages,

                "percentage": item.percentage

            })

        history = []

        for item in recent_history:

            history.append({

                "activity": item.activity,

                "title": item.title,

                "pdf_id": item.pdf_id,

                "page_number": item.page_number,

                "created_at": str(item.created_at)

            })

        return jsonify({

            "success": True,

            "statistics": {

                "books": total_books,

                "pdfs": total_pdfs,

                "chunks": total_chunks,

                "favourites": total_favourites,

                "notes": total_notes,

                "highlights": total_highlights

            },

            "reading_progress": progress,

            "recent_activity": history

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500