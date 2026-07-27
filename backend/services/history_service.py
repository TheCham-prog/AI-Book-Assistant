from database import db
from models import History


class HistoryService:

    # =====================================================
    # Add History
    # =====================================================

    def add_history(
        self,
        user_id,
        activity,
        title,
        pdf_id=None,
        page_number=0
    ):

        try:

            user_id = int(user_id)

            history = History(

                user_id=user_id,

                activity=activity,

                title=title,

                pdf_id=pdf_id,

                page_number=page_number

            )

            db.session.add(history)

            db.session.commit()

            return {

                "success": True,

                "message": "History added successfully.",

                "history": {

                    "id": history.id,

                    "user_id": history.user_id,

                    "activity": history.activity,

                    "title": history.title,

                    "pdf_id": history.pdf_id,

                    "page_number": history.page_number,

                    "created_at": history.created_at.strftime(
                        "%d-%m-%Y %H:%M:%S"
                    )

                }

            }

        except Exception as e:

            db.session.rollback()

            return {

                "success": False,

                "message": str(e)

            }

    # =====================================================
    # Get History
    # =====================================================

    def get_history(
        self,
        user_id
    ):

        try:

            user_id = int(user_id)

            rows = History.query.filter_by(

                user_id=user_id

            ).order_by(

                History.created_at.desc()

            ).all()

            history = []

            for row in rows:

                history.append({

                    "id": row.id,

                    "user_id": row.user_id,

                    "activity": row.activity,

                    "title": row.title,

                    "pdf_id": row.pdf_id,

                    "page_number": row.page_number,

                    "created_at": row.created_at.strftime(
                        "%d-%m-%Y %H:%M:%S"
                    )

                })

            return {

                "success": True,

                "count": len(history),

                "history": history

            }

        except Exception as e:

            return {

                "success": False,

                "message": str(e)

            }

    # =====================================================
    # Clear History
    # =====================================================

    def clear_history(
        self,
        user_id
    ):

        try:

            user_id = int(user_id)

            History.query.filter_by(

                user_id=user_id

            ).delete()

            db.session.commit()

            return {

                "success": True,

                "message": "History cleared successfully."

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

history_service = HistoryService()