from flask import Blueprint
from flask import request
from flask import jsonify

from database import db
from models import PDF
from services.reading_progress_service import reading_progress_service
from services.history_service import history_service

reading = Blueprint(
    "reading",
    __name__
)

# =====================================================
# Save Reading Progress
# =====================================================

@reading.route(
    "/reading/progress",
    methods=["POST"]
)
def save_progress():

    try:

        data = request.get_json()

        if not data:

            return jsonify({

                "success": False,

                "message": "No JSON data received."

            }), 400

        user_id = data.get("user_id")
        pdf_id = data.get("pdf_id")
        current_page = data.get("current_page")
        total_pages = data.get("total_pages")

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        if pdf_id is None:

            return jsonify({

                "success": False,

                "message": "PDF ID is required."

            }), 400

        if current_page is None:

            return jsonify({

                "success": False,

                "message": "Current page is required."

            }), 400

        if total_pages is None:

            return jsonify({

                "success": False,

                "message": "Total pages are required."

            }), 400

        result = reading_progress_service.save_progress(

            user_id=int(user_id),

            pdf_id=int(pdf_id),

            current_page=int(current_page),

            total_pages=int(total_pages)

        )

        pdf = db.session.get(PDF, int(pdf_id))

        if pdf:

            try:

                history_service.add_history(

                    user_id=int(user_id),

                    activity="Reading Progress",

                    title=pdf.title,

                    pdf_id=pdf.id,

                    page_number=int(current_page)

                )

            except Exception:
                pass

        return jsonify(result)

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Get Reading Progress
# =====================================================

@reading.route(
    "/reading/progress/<int:pdf_id>",
    methods=["GET"]
)
def get_progress(pdf_id):

    try:

        user_id = request.args.get("user_id")

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        result = reading_progress_service.get_progress(

            user_id=int(user_id),

            pdf_id=pdf_id

        )

        return jsonify(result)

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Open PDF
# =====================================================

@reading.route(
    "/reading/open",
    methods=["POST"]
)
def open_pdf():

    try:

        data = request.get_json()

        if not data:

            return jsonify({

                "success": False,

                "message": "No JSON data received."

            }), 400

        user_id = data.get("user_id")
        pdf_id = data.get("pdf_id")

        if not user_id:

            return jsonify({

                "success": False,

                "message": "User ID is required."

            }), 400

        if pdf_id is None:

            return jsonify({

                "success": False,

                "message": "PDF ID is required."

            }), 400

        pdf = db.session.get(PDF, int(pdf_id))

        if pdf is None:

            return jsonify({

                "success": False,

                "message": "PDF not found."

            }), 404

        try:

            history_service.add_history(

                user_id=int(user_id),

                activity="Opened PDF",

                title=pdf.title,

                pdf_id=pdf.id,

                page_number=1

            )

        except Exception:
            pass

        return jsonify({

            "success": True,

            "message": "PDF opened successfully."

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500