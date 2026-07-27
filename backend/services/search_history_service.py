from database import db
from models import SearchHistory


class SearchHistoryService:

    # =====================================================
    # Add Search History
    # =====================================================

    def add_search(
        self,
        keyword
    ):

        keyword = keyword.strip()

        if keyword == "":

            return {

                "success": False,

                "message": "Keyword cannot be empty."

            }

        search = SearchHistory(

            keyword=keyword

        )

        db.session.add(search)

        db.session.commit()

        return {

            "success": True,

            "message": "Search history saved.",

            "history": {

                "id": search.id,

                "keyword": search.keyword,

                "searched_at": str(search.searched_at)

            }

        }

    # =====================================================
    # Get All Search History
    # =====================================================

    def get_history(self):

        history = SearchHistory.query.order_by(

            SearchHistory.searched_at.desc()

        ).all()

        result = []

        for item in history:

            result.append({

                "id": item.id,

                "keyword": item.keyword,

                "searched_at": str(item.searched_at)

            })

        return result

    # =====================================================
    # Delete One Search
    # =====================================================

    def delete_history(
        self,
        history_id
    ):

        history = SearchHistory.query.get(

            int(history_id)

        )

        if history is None:

            return {

                "success": False,

                "message": "Search history not found."

            }

        db.session.delete(history)

        db.session.commit()

        return {

            "success": True,

            "message": "Search history deleted successfully."

        }

    # =====================================================
    # Clear All Search History
    # =====================================================

    def clear_history(self):

        SearchHistory.query.delete()

        db.session.commit()

        return {

            "success": True,

            "message": "All search history cleared."

        }


# =====================================================
# Global Service Object
# =====================================================

search_history_service = SearchHistoryService()