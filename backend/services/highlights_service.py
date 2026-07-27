from database import db
from models import Highlight
from services.history_service import history_service


class HighlightService:

    # =====================================================
    # Add Highlight
    # =====================================================

    def add_highlight(
        self,
        user_id,
        pdf_id,
        page_number,
        selected_text,
        color="yellow"
    ):

        try:

            user_id = int(user_id)
            pdf_id = int(pdf_id)
            page_number = int(page_number)

            selected_text = str(selected_text).strip()

            if selected_text == "":

                return {

                    "success": False,

                    "message": "Selected text cannot be empty."

                }

            highlight = Highlight(

                user_id=user_id,

                pdf_id=pdf_id,

                page_number=page_number,

                selected_text=selected_text,

                color=color

            )

            db.session.add(highlight)
            db.session.commit()

            try:

                history_service.add_history(

                    user_id=user_id,

                    activity="Highlight Added",

                    title=f"Page {page_number}",

                    pdf_id=pdf_id,

                    page_number=page_number

                )

            except Exception:
                pass

            return {

                "success": True,

                "message": "Highlight added successfully.",

                "highlight": self.serialize(highlight)

            }

        except Exception as e:

            db.session.rollback()

            return {

                "success": False,

                "message": str(e)

            }

    # =====================================================
    # Get Highlights
    # =====================================================

    def get_highlights(
        self,
        user_id,
        pdf_id
    ):

        try:

            user_id = int(user_id)
            pdf_id = int(pdf_id)

            highlights = Highlight.query.filter_by(

                user_id=user_id,

                pdf_id=pdf_id

            ).order_by(

                Highlight.page_number.asc(),

                Highlight.created_at.asc()

            ).all()

            return [

                self.serialize(h)

                for h in highlights

            ]

        except Exception as e:

            print(e)

            return []

    # =====================================================
    # Delete Highlight
    # =====================================================

    def delete_highlight(
        self,
        user_id,
        highlight_id
    ):

        try:

            user_id = int(user_id)

            highlight = Highlight.query.filter_by(

                id=int(highlight_id),

                user_id=user_id

            ).first()

            if highlight is None:

                return {

                    "success": False,

                    "message": "Highlight not found."

                }

            try:

                history_service.add_history(

                    user_id=user_id,

                    activity="Highlight Deleted",

                    title=f"Page {highlight.page_number}",

                    pdf_id=highlight.pdf_id,

                    page_number=highlight.page_number

                )

            except Exception:
                pass

            db.session.delete(highlight)

            db.session.commit()

            return {

                "success": True,

                "message": "Highlight deleted successfully."

            }

        except Exception as e:

            db.session.rollback()

            return {

                "success": False,

                "message": str(e)

            }

    # =====================================================
    # Serialize
    # =====================================================

    def serialize(self, highlight):

        return {

            "id": highlight.id,

            "user_id": highlight.user_id,

            "pdf_id": highlight.pdf_id,

            "page_number": highlight.page_number,

            "selected_text": highlight.selected_text,

            "color": highlight.color,

            "created_at": highlight.created_at.strftime(
                "%d-%m-%Y %H:%M:%S"
            ) if highlight.created_at else None,

            "updated_at": highlight.updated_at.strftime(
                "%d-%m-%Y %H:%M:%S"
            ) if highlight.updated_at else None

        }


# =====================================================
# Global Object
# =====================================================

highlight_service = HighlightService()