from flask import Blueprint
from flask import jsonify
from flask import request

from services.recommendation import recommendation_engine

recommendation = Blueprint(
    "recommendation",
    __name__
)


@recommendation.route(
    "/recommend",
    methods=["GET"]
)
def recommend():

    title = request.args.get("title")
    genre = request.args.get("genre")
    author = request.args.get("author")

    if title:

        books = recommendation_engine.similar_books(
            title
        )

        return jsonify({

            "success": True,

            "type": "similar",

            "books": books

        })

    if genre:

        books = recommendation_engine.genre_books(
            genre
        )

        return jsonify({

            "success": True,

            "type": "genre",

            "books": books

        })

    if author:

        books = recommendation_engine.author_books(
            author
        )

        return jsonify({

            "success": True,

            "type": "author",

            "books": books

        })

    return jsonify({

        "success": False,

        "message": "No recommendation query."

    })