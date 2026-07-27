from database import db
from models import Favorite
from services.history_service import history_service


class FavouriteService:

    # =====================================================
    # Add Favourite
    # =====================================================

    def add_favourite(
        self,
        user_id,
        book_id,
        title,
        authors="",
        thumbnail=""
    ):

        try:

            user_id = int(user_id)
            book_id = str(book_id).strip()
            title = str(title).strip()
            authors = str(authors).strip() if authors else ""
            thumbnail = str(thumbnail).strip() if thumbnail else ""

            if not book_id:

                return {
                    "success": False,
                    "message": "Book ID is required."
                }

            if not title:

                return {
                    "success": False,
                    "message": "Book title is required."
                }

            existing = Favorite.query.filter_by(
                user_id=user_id,
                book_id=book_id
            ).first()

            if existing:

                return {
                    "success": False,
                    "message": "Book already exists in favourites."
                }

            favourite = Favorite(
                user_id=user_id,
                book_id=book_id,
                title=title,
                authors=authors,
                thumbnail=thumbnail
            )

            db.session.add(favourite)
            db.session.commit()

            try:
                history_service.add_history(
                    user_id=user_id,
                    activity="Added Favourite",
                    title=title,
                    pdf_id=None
                )
            except Exception:
                pass

            return {

                "success": True,

                "message": "Favourite added successfully.",

                "favourite": {

                    "id": favourite.id,
                    "user_id": favourite.user_id,
                    "book_id": favourite.book_id,
                    "title": favourite.title,
                    "authors": favourite.authors,
                    "thumbnail": favourite.thumbnail,
                    "created_at": str(favourite.created_at)

                }

            }

        except Exception as e:

            db.session.rollback()

            return {

                "success": False,

                "message": str(e)

            }

    # =====================================================
    # Get All Favourites
    # =====================================================

    def get_favourites(
        self,
        user_id
    ):

        try:

            user_id = int(user_id)

            favourites = Favorite.query.filter_by(
                user_id=user_id
            ).order_by(
                Favorite.created_at.desc()
            ).all()

            result = []

            for fav in favourites:

                result.append({

                    "id": fav.id,

                    "user_id": fav.user_id,

                    "book_id": fav.book_id,

                    "title": fav.title,

                    "authors": fav.authors,

                    "thumbnail": fav.thumbnail,

                    "created_at": str(fav.created_at)

                })

            return result

        except Exception as e:

            print(e)

            return []

    # =====================================================
    # Delete Favourite
    # =====================================================

    def delete_favourite(
        self,
        favourite_id
    ):

        try:

            favourite = db.session.get(
                Favorite,
                int(favourite_id)
            )

            if favourite is None:

                return {

                    "success": False,

                    "message": "Favourite not found."

                }

            try:

                history_service.add_history(

                    user_id=favourite.user_id,

                    activity="Removed Favourite",

                    title=favourite.title,

                    pdf_id=None

                )

            except Exception:
                pass

            db.session.delete(favourite)

            db.session.commit()

            return {

                "success": True,

                "message": "Favourite removed successfully."

            }

        except Exception as e:

            db.session.rollback()

            return {

                "success": False,

                "message": str(e)

            }


# =====================================================
# Global Service Object
# =====================================================

favourite_service = FavouriteService()