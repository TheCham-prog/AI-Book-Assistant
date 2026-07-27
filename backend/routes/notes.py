from flask import Blueprint
from flask import request
from flask import jsonify

from services.notes_service import notes_service

# =====================================================
# Blueprint
# =====================================================

notes = Blueprint(
    "notes",
    __name__
)

# =====================================================
# Add Note
# POST /notes
# =====================================================

@notes.route(
    "/notes",
    methods=["POST"]
)
def create_note():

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
        note = data.get("note")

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

        if not note:

            return jsonify({

                "success": False,
                "message": "Note cannot be empty."

            }), 400

        result = notes_service.add_note(

            user_id=int(user_id),

            pdf_id=int(pdf_id),

            page_number=int(page_number),

            note=note.strip()

        )

        return jsonify(result)

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Get Notes
# GET /notes/<pdf_id>?user_id=1
# =====================================================

@notes.route(
    "/notes/<int:pdf_id>",
    methods=["GET"]
)
def get_notes(pdf_id):

    try:

        user_id = request.args.get("user_id")

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        result = notes_service.get_notes(

            user_id=int(user_id),

            pdf_id=pdf_id

        )

        return jsonify({

            "success": True,

            "count": len(result),

            "notes": result

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Update Note
# PUT /notes/<note_id>
# =====================================================

@notes.route(
    "/notes/<int:note_id>",
    methods=["PUT"]
)
def update_note(note_id):

    try:

        data = request.get_json()

        if not data:

            return jsonify({

                "success": False,

                "message": "No data received."

            }), 400

        note = data.get("note")

        if not note:

            return jsonify({

                "success": False,

                "message": "Note cannot be empty."

            }), 400

        result = notes_service.update_note(

            note_id,

            note.strip()

        )

        if result is None:

            return jsonify({

                "success": False,

                "message": "Note not found."

            }), 404

        return jsonify({

            "success": True,

            "message": "Note updated successfully.",

            "note": result

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Delete Note
# DELETE /notes/<note_id>
# =====================================================

@notes.route(
    "/notes/<int:note_id>",
    methods=["DELETE"]
)
def delete_note(note_id):

    try:

        success = notes_service.delete_note(note_id)

        if success:

            return jsonify({

                "success": True,

                "message": "Note deleted successfully."

            })

        return jsonify({

            "success": False,

            "message": "Note not found."

        }), 404

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500