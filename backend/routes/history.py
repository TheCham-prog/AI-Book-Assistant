from flask import Blueprint
from flask import request
from flask import jsonify

from services.history_service import history_service

# =====================================================
# Blueprint
# =====================================================

history = Blueprint(
    "history",
    __name__
)

# =====================================================
# Add History
# POST /history
# =====================================================

@history.route(
    "/history",
    methods=["POST"]
)
def add_history():

    try:

        data = request.get_json()

        if not data:

            return jsonify({

                "success": False,

                "message": "No JSON data received."

            }), 400

        user_id = data.get("user_id")
        activity = data.get("activity")
        title = data.get("title")
        pdf_id = data.get("pdf_id")
        page_number = data.get("page_number", 0)

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        if not activity:

            return jsonify({

                "success": False,

                "message": "Activity is required."

            }), 400

        if not title:

            return jsonify({

                "success": False,

                "message": "Title is required."

            }), 400

        result = history_service.add_history(

            user_id=int(user_id),

            activity=activity,

            title=title,

            pdf_id=pdf_id,

            page_number=int(page_number)

        )

        return jsonify(result)

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Get User History
# GET /history?user_id=1
# =====================================================

@history.route(
    "/history",
    methods=["GET"]
)
def get_history():

    try:

        user_id = request.args.get("user_id")

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        result = history_service.get_history(

            int(user_id)

        )

        return jsonify(result)

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Clear User History
# DELETE /history
# =====================================================

@history.route(
    "/history",
    methods=["DELETE"]
)
def clear_history():

    try:

        data = request.get_json()

        if not data:

            return jsonify({

                "success": False,

                "message": "No JSON data received."

            }), 400

        user_id = data.get("user_id")

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        result = history_service.clear_history(

            int(user_id)

        )

        return jsonify(result)

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500