import os

from flask import Blueprint
from flask import request
from flask import jsonify
from flask import current_app
from flask import send_from_directory

from werkzeug.utils import secure_filename

from database import db

from models import (
    User,
    PDF,
    PDFChunk,
    Note,
    Highlight,
    Favorite
)

profile = Blueprint(
    "profile",
    __name__
)

# =====================================================
# Allowed Image Extensions
# =====================================================

ALLOWED_EXTENSIONS = {

    "png",

    "jpg",

    "jpeg"

}


def allowed_file(filename):

    return (

        "." in filename

        and

        filename.rsplit(".", 1)[1].lower()

        in ALLOWED_EXTENSIONS

    )


# =====================================================
# Get Profile
# =====================================================

@profile.route(
    "/profile",
    methods=["GET"]
)
def get_profile():

    try:

        user_id = request.args.get("user_id")

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        user = db.session.get(User, int(user_id))

        if user is None:

            return jsonify({

                "success": False,

                "message": "User not found."

            }), 404

        return jsonify({

            "success": True,

            "user": {

                "id": user.id,

                "name": user.name,

                "email": user.email,

                "profile_image": user.profile_image,

                "created_at": user.created_at.strftime(
                    "%d-%m-%Y"
                )

            }

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Update Profile
# =====================================================

@profile.route(
    "/profile",
    methods=["PUT"]
)
def update_profile():

    try:

        data = request.get_json()

        user_id = data.get("user_id")

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        user = db.session.get(User, int(user_id))

        if user is None:

            return jsonify({

                "success": False,

                "message": "User not found."

            }), 404

        if data.get("name"):

            user.name = data["name"].strip()

        if data.get("email"):

            user.email = data["email"].strip()

        db.session.commit()

        return jsonify({

            "success": True,

            "message": "Profile updated successfully."

        })

    except Exception as e:

        db.session.rollback()

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Upload Profile Picture
# =====================================================

@profile.route(
    "/profile/upload",
    methods=["POST"]
)
def upload_profile_picture():

    try:

        user_id = request.form.get("user_id")

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        user = db.session.get(User, int(user_id))

        if user is None:

            return jsonify({

                "success": False,

                "message": "User not found."

            }), 404

        if "image" not in request.files:

            return jsonify({

                "success": False,

                "message": "No image selected."

            }), 400

        image = request.files["image"]

        if image.filename == "":

            return jsonify({

                "success": False,

                "message": "No image selected."

            }), 400

        if not allowed_file(image.filename):

            return jsonify({

                "success": False,

                "message": "Only JPG, JPEG and PNG files are allowed."

            }), 400

        filename = secure_filename(image.filename)

        filename = f"user_{user.id}_{filename}"

        save_path = os.path.join(

            current_app.config["PROFILE_FOLDER"],

            filename

        )

        image.save(save_path)

        user.profile_image = filename

        db.session.commit()

        return jsonify({

            "success": True,

            "message": "Profile picture uploaded successfully.",

            "image": filename

        })

    except Exception as e:

        db.session.rollback()

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Change Password
# =====================================================

@profile.route(
    "/change-password",
    methods=["PUT"]
)
def change_password():

    try:

        data = request.get_json()

        user_id = data.get("user_id")

        old_password = data.get("old_password")

        new_password = data.get("new_password")

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        user = db.session.get(User, int(user_id))

        if user is None:

            return jsonify({

                "success": False,

                "message": "User not found."

            }), 404

        if user.password != old_password:

            return jsonify({

                "success": False,

                "message": "Old password is incorrect."

            }), 400

        user.password = new_password

        db.session.commit()

        return jsonify({

            "success": True,

            "message": "Password changed successfully."

        })

    except Exception as e:

        db.session.rollback()

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Dashboard Statistics
# =====================================================

@profile.route(
    "/dashboard",
    methods=["GET"]
)
def dashboard_statistics():

    try:

        user_id = request.args.get("user_id")

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        user_id = int(user_id)

        return jsonify({

            "success": True,

            "statistics": {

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

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Serve Profile Images
# =====================================================

@profile.route(
    "/uploads/profile/<filename>"
)
def profile_image(filename):

    return send_from_directory(

        current_app.config["PROFILE_FOLDER"],

        filename

    )