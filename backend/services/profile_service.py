from database import db

from models import (
    User,
    PDF,
    PDFChunk,
    Note,
    Highlight,
    Favorite
)


class ProfileService:

    # =====================================================
    # Get User Profile
    # =====================================================

    def get_profile(
        self,
        user_id
    ):

        try:

            user = db.session.get(
                User,
                int(user_id)
            )

            if user is None:

                return None

            return {

                "id": user.id,

                "name": user.name,

                "email": user.email,

                "profile_image": user.profile_image,

                "created_at": user.created_at.strftime(
                    "%d-%m-%Y"
                )

            }

        except Exception as e:

            print(e)

            return None

    # =====================================================
    # Update Profile
    # =====================================================

    def update_profile(
        self,
        user_id,
        name=None,
        email=None
    ):

        try:

            user = db.session.get(
                User,
                int(user_id)
            )

            if user is None:

                return False

            if name:

                user.name = name.strip()

            if email:

                user.email = email.strip()

            db.session.commit()

            return True

        except Exception as e:

            db.session.rollback()

            print(e)

            return False

    # =====================================================
    # Change Password
    # =====================================================

    def change_password(
        self,
        user_id,
        old_password,
        new_password
    ):

        try:

            user = db.session.get(
                User,
                int(user_id)
            )

            if user is None:

                return (

                    False,

                    "User not found."

                )

            if user.password != old_password:

                return (

                    False,

                    "Old password is incorrect."

                )

            user.password = new_password

            db.session.commit()

            return (

                True,

                "Password changed successfully."

            )

        except Exception as e:

            db.session.rollback()

            print(e)

            return (

                False,

                str(e)

            )

    # =====================================================
    # Dashboard Statistics
    # =====================================================

    def dashboard_statistics(
        self,
        user_id
    ):

        try:

            user_id = int(user_id)

            statistics = {

                "books": Favorite.query.filter_by(
                    user_id=user_id
                ).count(),

                "pdfs": PDF.query.filter_by(
                    user_id=user_id
                ).count(),

                "chunks": PDFChunk.query.join(PDF).filter(
                    PDF.user_id == user_id
                ).count(),

                "notes": Note.query.filter_by(
                    user_id=user_id
                ).count(),

                "highlights": Highlight.query.filter_by(
                    user_id=user_id
                ).count(),

                "favourites": Favorite.query.filter_by(
                    user_id=user_id
                ).count()

            }

            return statistics

        except Exception as e:

            print(e)

            return {

                "books": 0,

                "pdfs": 0,

                "chunks": 0,

                "notes": 0,

                "highlights": 0,

                "favourites": 0

            }


# =====================================================
# Global Service Object
# =====================================================

profile_service = ProfileService()