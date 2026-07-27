from flask import Blueprint
from flask import request
from flask import jsonify

from services.search_history_service import search_history_service


search_history = Blueprint(
    "search_history",
    __name__
)


# =====================================================
# Save Search History
# POST /search-history
# =====================================================

@search_history.route(
    "/search-history",
    methods=["POST"]
)
def save_search():

    try:

        data = request.get_json()

        if not data:

            return jsonify({

                "success": False,

                "message": "No JSON data received."

            }), 400

        keyword = data.get("keyword")

        if not keyword:

            return jsonify({

                "success": False,

                "message": "Keyword is required."

            }), 400

        result = search_history_service.add_search(
            keyword
        )

        return jsonify(result)

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Get Search History
# GET /search-history
# =====================================================

@search_history.route(
    "/search-history",
    methods=["GET"]
)
def get_search_history():

    try:

        result = search_history_service.get_history()

        return jsonify({

            "success": True,

            "count": len(result),

            "history": result

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Delete One Search
# DELETE /search-history/<id>
# =====================================================

@search_history.route(
    "/search-history/<int:history_id>",
    methods=["DELETE"]
)
def delete_search(history_id):

    try:

        result = search_history_service.delete_history(
            history_id
        )

        return jsonify(result)

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Clear All Search History
# DELETE /search-history
# =====================================================

@search_history.route(
    "/search-history",
    methods=["DELETE"]
)
def clear_history():

    try:

        result = search_history_service.clear_history()

        return jsonify(result)

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500