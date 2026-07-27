from database import db
from models import ReadingProgress


class ReadingProgressService:

    # =====================================================
    # Save Reading Progress
    # =====================================================

    def save_progress(
        self,
        user_id,
        pdf_id,
        current_page,
        total_pages
    ):

        try:

            user_id = int(user_id)
            pdf_id = int(pdf_id)
            current_page = int(current_page)
            total_pages = int(total_pages)

            if total_pages <= 0:

                return {

                    "success": False,

                    "message": "Total pages must be greater than zero."

                }

            if current_page < 1:
                current_page = 1

            if current_page > total_pages:
                current_page = total_pages

            percentage = round(
                (current_page / total_pages) * 100,
                2
            )

            progress = ReadingProgress.query.filter_by(

                user_id=user_id,

                pdf_id=pdf_id

            ).first()

            if progress is None:

                progress = ReadingProgress(

                    user_id=user_id,

                    pdf_id=pdf_id,

                    current_page=current_page,

                    total_pages=total_pages,

                    percentage=percentage

                )

                db.session.add(progress)

            else:

                progress.current_page = current_page

                progress.total_pages = total_pages

                progress.percentage = percentage

            db.session.commit()

            return {

                "success": True,

                "message": "Reading progress saved successfully.",

                "progress": {

                    "id": progress.id,

                    "user_id": progress.user_id,

                    "pdf_id": progress.pdf_id,

                    "current_page": progress.current_page,

                    "total_pages": progress.total_pages,

                    "percentage": progress.percentage

                }

            }

        except Exception as e:

            db.session.rollback()

            return {

                "success": False,

                "message": str(e)

            }

    # =====================================================
    # Get Reading Progress
    # =====================================================

    def get_progress(
        self,
        user_id,
        pdf_id
    ):

        try:

            user_id = int(user_id)
            pdf_id = int(pdf_id)

            progress = ReadingProgress.query.filter_by(

                user_id=user_id,

                pdf_id=pdf_id

            ).first()

            if progress is None:

                return {

                    "success": False,

                    "message": "Reading progress not found."

                }

            return {

                "success": True,

                "progress": {

                    "id": progress.id,

                    "user_id": progress.user_id,

                    "pdf_id": progress.pdf_id,

                    "current_page": progress.current_page,

                    "total_pages": progress.total_pages,

                    "percentage": progress.percentage

                }

            }

        except Exception as e:

            return {

                "success": False,

                "message": str(e)

            }

    # =====================================================
    # Reset Reading Progress
    # =====================================================

    def reset_progress(
        self,
        user_id,
        pdf_id
    ):

        try:

            user_id = int(user_id)
            pdf_id = int(pdf_id)

            progress = ReadingProgress.query.filter_by(

                user_id=user_id,

                pdf_id=pdf_id

            ).first()

            if progress is None:

                return {

                    "success": False,

                    "message": "Reading progress not found."

                }

            db.session.delete(progress)

            db.session.commit()

            return {

                "success": True,

                "message": "Reading progress reset successfully."

            }

        except Exception as e:

            db.session.rollback()

            return {

                "success": False,

                "message": str(e)

            }


# =====================================================
# Global Object
# =====================================================

reading_progress_service = ReadingProgressService()