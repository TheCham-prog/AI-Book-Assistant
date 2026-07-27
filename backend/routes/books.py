from flask import Blueprint, request, jsonify

from services.google_books import search_google_books
from services.open_library import search_open_library
from services.history_service import history_service

books = Blueprint("books", __name__)

# ==========================================
# Search Books
# ==========================================

@books.route("/search", methods=["GET"])
def search():

    query = request.args.get("q", "").strip()

    if not query:
        return jsonify({
            "success": False,
            "message": "Query is required"
        }), 400

    # ----------------------------------
    # Save Search History
    # ----------------------------------

    history_service.add_history(
        activity="Book Search",
        title=query
    )

    # ----------------------------------
    # Search Google Books
    # ----------------------------------

    result = search_google_books(query)

    # ----------------------------------
    # Fallback to Open Library
    # ----------------------------------

    if not result:
        print("Google Books failed. Using Open Library...")
        result = search_open_library(query)

    return jsonify({
        "success": True,
        "source": "Google Books" if result else "Open Library",
        "total": len(result),
        "books": result
    })