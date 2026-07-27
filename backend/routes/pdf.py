import os

from flask import (
    Blueprint,
    request,
    jsonify,
    current_app,
    send_file
)

from werkzeug.utils import secure_filename
from PyPDF2 import PdfReader

from database import db

from models import (
    PDF,
    PDFChunk
)

from services.chunker import chunk_pdf
from services.rag import build_pdf_index
from services.history_service import history_service


pdf = Blueprint(
    "pdf",
    __name__
)


# =====================================================
# Upload PDF
# =====================================================

@pdf.route("/upload", methods=["POST"])
def upload_pdf():

    try:

        user_id = request.form.get("user_id")

        if not user_id:

            return jsonify({
                "success": False,
                "message": "User ID is required."
            }), 400

        if "pdf" not in request.files:

            return jsonify({
                "success": False,
                "message": "No PDF selected."
            }), 400

        file = request.files["pdf"]

        if file.filename == "":

            return jsonify({
                "success": False,
                "message": "No file selected."
            }), 400

        filename = secure_filename(file.filename)

        filepath = os.path.join(
            current_app.config["UPLOAD_FOLDER"],
            filename
        )

        file.save(filepath)

        reader = PdfReader(filepath)

        total_pages = len(reader.pages)

        pdf_text = ""

        for page in reader.pages:

            text = page.extract_text()

            if text:

                pdf_text += text + "\n"

        pdf_data = PDF(

            user_id=int(user_id),

            title=filename,

            filename=filename,

            filepath=filepath,

            file_size=os.path.getsize(filepath),

            pages=total_pages,

            extracted_text=pdf_text,

            upload_status="processing",

            embedding_status="pending"

        )

        db.session.add(pdf_data)
        db.session.commit()

        chunks = chunk_pdf(filepath)

        for chunk in chunks:

            db.session.add(

                PDFChunk(

                    pdf_id=pdf_data.id,

                    page_number=chunk["page_number"],

                    chunk_number=chunk["chunk_number"],

                    chunk_text=chunk["text"],

                    embedding_created=True

                )

            )

        db.session.commit()

        build_pdf_index(
            pdf_data.id,
            chunks
        )

        pdf_data.total_chunks = len(chunks)
        pdf_data.upload_status = "completed"
        pdf_data.embedding_status = "indexed"

        db.session.commit()

        history_service.add_history(

            user_id=user_id,

            activity="Uploaded PDF",

            title=pdf_data.title,

            pdf_id=pdf_data.id,

            page_number=1

        )

        return jsonify({

            "success": True,

            "message": "PDF uploaded successfully.",

            "pdf_id": pdf_data.id,

            "filename": filename,

            "pages": total_pages,

            "chunks_created": len(chunks)

        })

    except Exception as e:

        db.session.rollback()

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500


# =====================================================
# Open PDF
# =====================================================

@pdf.route("/open/<int:pdf_id>", methods=["GET"])
def open_pdf(pdf_id):

    user_id = request.args.get("user_id")

    if not user_id:

        return jsonify({

            "success": False,

            "message": "User ID is required."

        }), 400

    pdf_data = db.session.get(
        PDF,
        pdf_id
    )

    if pdf_data is None:

        return jsonify({

            "success": False,

            "message": "PDF not found."

        }), 404

    if pdf_data.user_id != int(user_id):

        return jsonify({

            "success": False,

            "message": "Access denied."

        }), 403

    history_service.add_history(

        user_id=user_id,

        activity="Opened PDF",

        title=pdf_data.title,

        pdf_id=pdf_data.id,

        page_number=1

    )

    return jsonify({

        "success": True,

        "pdf": {

            "id": pdf_data.id,

            "title": pdf_data.title,

            "filename": pdf_data.filename,

            "pages": pdf_data.pages,

            "filepath": pdf_data.filepath

        }

    })


# =====================================================
# Download PDF
# =====================================================

@pdf.route("/download/<int:pdf_id>", methods=["GET"])
def download_pdf(pdf_id):

    user_id = request.args.get("user_id")

    if not user_id:

        return jsonify({

            "success": False,

            "message": "User ID is required."

        }), 400

    pdf_data = db.session.get(
        PDF,
        pdf_id
    )

    if pdf_data is None:

        return jsonify({

            "success": False,

            "message": "PDF not found."

        }), 404

    if pdf_data.user_id != int(user_id):

        return jsonify({

            "success": False,

            "message": "Access denied."

        }), 403

    history_service.add_history(

        user_id=user_id,

        activity="Downloaded PDF",

        title=pdf_data.title,

        pdf_id=pdf_data.id,

        page_number=1

    )

    return send_file(

        pdf_data.filepath,

        as_attachment=True,

        download_name=pdf_data.filename

    )