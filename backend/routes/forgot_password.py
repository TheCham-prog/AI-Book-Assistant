from flask import (
    Blueprint,
    request,
    jsonify
)

from database import db

from models import User

forgot_password = Blueprint(
    "forgot_password",
    __name__
)


@forgot_password.route(
    "/forgot-password",
    methods=["POST"]
)
def reset_password():

    try:

        data = request.get_json()

        email = data.get("email")

        password = data.get("password")

        if not email or not password:

            return jsonify({

                "success": False,

                "message": "Email and password required."

            }),400

        user = User.query.filter_by(

            email=email

        ).first()

        if not user:

            return jsonify({

                "success": False,

                "message": "Email not found."

            }),404

        user.password = password

        db.session.commit()

        return jsonify({

            "success": True,

            "message": "Password updated successfully."

        })

    except Exception as e:

        db.session.rollback()

        return jsonify({

            "success": False,

            "message": str(e)

        }),500