import os

from flask import (
    Blueprint,
    request,
    jsonify,
    current_app
)

from services.pdf_reader import (
    read_pdf,
    read_page,
    read_chapter
)

from services.summarizer import (
    summarize_book,
    summarize_page,
    summarize_chapter
)

from services.history_service import history_service

summarize = Blueprint(
    "summarize",
    __name__
)


# =====================================================
# Book Summary
# =====================================================

@summarize.route("/summarize", methods=["POST"])
def summarize_pdf():

    try:

        data = request.get_json()

        if not data:
            return jsonify({
                "success": False,
                "message": "No JSON data received."
            }), 400

        filename = data.get("filename")

        if not filename:
            return jsonify({
                "success": False,
                "message": "Filename is required."
            }), 400

        filepath = os.path.join(
            current_app.config["UPLOAD_FOLDER"],
            filename
        )

        if not os.path.exists(filepath):
            return jsonify({
                "success": False,
                "message": "PDF not found."
            }), 404

        text = read_pdf(filepath)

        ai_response = summarize_book(text)

        history_service.add_history(
            activity="Book Summary",
            title=filename
        )

        return jsonify({

            "success": True,

            "provider": ai_response["provider"],

            "summary": ai_response["answer"],

            "timestamp": ai_response["timestamp"]

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Page Summary
# =====================================================

@summarize.route("/page-summary", methods=["POST"])
def page_summary():

    try:

        data = request.get_json()

        if not data:
            return jsonify({
                "success": False,
                "message": "No JSON data received."
            }), 400

        filename = data.get("filename")
        page = data.get("page")

        if filename is None or page is None:
            return jsonify({
                "success": False,
                "message": "filename and page are required."
            }), 400

        page = int(page)

        filepath = os.path.join(
            current_app.config["UPLOAD_FOLDER"],
            filename
        )

        if not os.path.exists(filepath):
            return jsonify({
                "success": False,
                "message": "PDF not found."
            }), 404

        text = read_page(
            filepath,
            page
        )

        ai_response = summarize_page(text)

        history_service.add_history(
            activity="Page Summary",
            title=filename,
            page_number=page
        )

        return jsonify({

            "success": True,

            "provider": ai_response["provider"],

            "summary": ai_response["answer"],

            "timestamp": ai_response["timestamp"]

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Chapter Summary
# =====================================================

@summarize.route("/chapter-summary", methods=["POST"])
def chapter_summary():

    try:

        data = request.get_json()

        if not data:
            return jsonify({
                "success": False,
                "message": "No JSON data received."
            }), 400

        filename = data.get("filename")
        start = data.get("start")
        end = data.get("end")

        if filename is None or start is None or end is None:
            return jsonify({
                "success": False,
                "message": "filename, start and end are required."
            }), 400

        start = int(start)
        end = int(end)

        filepath = os.path.join(
            current_app.config["UPLOAD_FOLDER"],
            filename
        )

        print("=" * 60)
        print("UPLOAD_FOLDER :", current_app.config["UPLOAD_FOLDER"])
        print("INPUT FILENAME:", filename)
        print("FULL PATH     :", filepath)
        print("FILE EXISTS   :", os.path.exists(filepath))

        print("\nFiles in upload folder:")
        for f in os.listdir(current_app.config["UPLOAD_FOLDER"]):
            print(" -", repr(f))
        print("=" * 60)

        
        if not os.path.exists(filepath):
            return jsonify({
                "success": False,
                "message": "PDF not found."
            }), 404

        text = read_chapter(
            filepath,
            start,
            end
        )

        ai_response = summarize_chapter(text)

        history_service.add_history(
            activity="Chapter Summary",
            title=f"{filename} (Pages {start}-{end})",
            page_number=start
        )

        return jsonify({

            "success": True,

            "provider": ai_response["provider"],

            "summary": ai_response["answer"],

            "timestamp": ai_response["timestamp"]

        })

    except Exception as e:

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500