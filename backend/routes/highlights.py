from flask import Blueprint
from flask import request
from flask import jsonify

from services.highlights_service import highlight_service

# =====================================================
# Blueprint
# =====================================================

highlights = Blueprint(
    "highlights",
    __name__
)

# =====================================================
# Add Highlight
# POST /highlights
# =====================================================

@highlights.route(
    "/highlights",
    methods=["POST"]
)
def add_highlight():

    try:

        data = request.get_json()

        if not data:

            return jsonify({

                "success": False,

                "message": "No data received."

            }), 400

        user_id = data.get("user_id")
        pdf_id = data.get("pdf_id")
        page_number = data.get("page_number")
        selected_text = data.get("selected_text")
        color = data.get("color", "yellow")

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        if not pdf_id:

            return jsonify({

                "success": False,

                "message": "PDF ID is required."

            }), 400

        if page_number is None:

            return jsonify({

                "success": False,

                "message": "Page number is required."

            }), 400

        if not selected_text:

            return jsonify({

                "success": False,

                "message": "Please select some text."

            }), 400

        result = highlight_service.add_highlight(

            user_id=int(user_id),

            pdf_id=int(pdf_id),

            page_number=int(page_number),

            selected_text=selected_text.strip(),

            color=color

        )

        return jsonify(result)

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Get Highlights
# GET /highlights/<pdf_id>?user_id=1
# =====================================================

@highlights.route(
    "/highlights/<int:pdf_id>",
    methods=["GET"]
)
def get_highlights(pdf_id):

    try:

        user_id = request.args.get("user_id")

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        result = highlight_service.get_highlights(

            user_id=int(user_id),

            pdf_id=pdf_id

        )

        return jsonify({

            "success": True,

            "count": len(result),

            "highlights": result

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Delete Highlight
# DELETE /highlights/<id>?user_id=1
# =====================================================

@highlights.route(
    "/highlights/<int:highlight_id>",
    methods=["DELETE"]
)
def delete_highlight(highlight_id):

    try:

        user_id = request.args.get("user_id")

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        result = highlight_service.delete_highlight(

            user_id=int(user_id),

            highlight_id=highlight_id

        )

        return jsonify(result)

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500