"""
Professional Recommendation Engine

Features
--------
✓ Similar Books
✓ Genre Recommendations
✓ Author Recommendations
✓ Google Books Integration
✓ Open Library Fallback
✓ Automatic History Logging
✓ Rich Book Information
✓ Better Logging
"""

from services.google_books import search_google_books
from services.open_library import search_open_library
from services.history_service import history_service


class RecommendationEngine:

    # ==========================================
    # Internal Search Method
    # ==========================================

    def _search_books(self, google_query, fallback_query):

        print("\n===================================")
        print("Searching Google Books...")
        print("Query:", google_query)
        print("===================================")

        books = search_google_books(google_query)

        if not books:

            print("Google Books returned no results.")
            print("Switching to Open Library...")

            books = search_open_library(fallback_query)

            print("Open Library returned:", len(books), "books")

        else:

            print("Google Books returned:", len(books), "books")

        return books[:10]

    # ==========================================
    # Similar Books
    # ==========================================

    def similar_books(self, title):

        print("\n========== SIMILAR BOOKS ==========")
        print("Title:", title)

        history_service.add_history(
            activity="Similar Books",
            title=title
        )

        return self._search_books(
            google_query=title,
            fallback_query=title
        )

    # ==========================================
    # Genre Recommendations
    # ==========================================

    def genre_books(self, genre):

        print("\n========== GENRE ==========")
        print("Genre:", genre)

        history_service.add_history(
            activity="Genre Recommendation",
            title=genre
        )

        return self._search_books(
            google_query=f"subject:{genre}",
            fallback_query=genre
        )

    # ==========================================
    # Author Recommendations
    # ==========================================

    def author_books(self, author):

        print("\n========== AUTHOR ==========")
        print("Author:", author)

        history_service.add_history(
            activity="Author Recommendation",
            title=author
        )

        return self._search_books(
            google_query=f"inauthor:{author}",
            fallback_query=author
        )


# ==========================================
# Global Object
# ==========================================

recommendation_engine = RecommendationEngine()