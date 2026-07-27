from flask import Blueprint, request, jsonify

from services.favourites_service import favourite_service

# =====================================================
# Blueprint
# =====================================================

favourites = Blueprint(
    "favourites",
    __name__
)

# =====================================================
# Add Favourite
# POST /favourites
# =====================================================

@favourites.route(
    "/favourites",
    methods=["POST"]
)
def add_favourite():

    try:

        data = request.get_json()

        if not data:

            return jsonify({

                "success": False,
                "message": "No data received."

            }), 400

        user_id = data.get("user_id")
        book_id = data.get("book_id")
        title = data.get("title")
        authors = data.get("authors", "")
        thumbnail = data.get("thumbnail", "")

        if not user_id:

            return jsonify({

                "success": False,
                "message": "User ID is required."

            }), 400

        if not book_id:

            return jsonify({

                "success": False,
                "message": "Book ID is required."

            }), 400

        if not title:

            return jsonify({

                "success": False,
                "message": "Book title is required."

            }), 400

        result = favourite_service.add_favourite(

            user_id=user_id,
            book_id=book_id,
            title=title,
            authors=authors,
            thumbnail=thumbnail

        )

        return jsonify(result)

    except Exception as e:

        return jsonify({

            "success": False,
            "message": str(e)

        }), 500


# =====================================================
# Get All Favourites
# GET /favourites?user_id=1
# =====================================================

@favourites.route(
    "/favourites",
    methods=["GET"]
)
def get_favourites():

    try:

        user_id = request.args.get("user_id")

        if not user_id:

            return jsonify({

                "success": False,
                "message": "User ID is required."

            }), 400

        favourites_list = favourite_service.get_favourites(
            user_id
        )

        return jsonify({

            "success": True,
            "count": len(favourites_list),
            "favourites": favourites_list

        })

    except Exception as e:

        return jsonify({

            "success": False,
            "message": str(e)

        }), 500


# =====================================================
# Delete Favourite
# DELETE /favourites/<id>
# =====================================================

@favourites.route(
    "/favourites/<int:favourite_id>",
    methods=["DELETE"]
)
def delete_favourite(favourite_id):

    try:

        result = favourite_service.delete_favourite(
            favourite_id
        )

        return jsonify(result)

    except Exception as e:

        return jsonify({

            "success": False,
            "message": str(e)

        }), 500