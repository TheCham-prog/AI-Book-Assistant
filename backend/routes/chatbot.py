from flask import Blueprint, request, jsonify

from services.chat_service import chat_with_pdf
from services.app_bot import app_bot
from services.faq import faq_service
from services.general_chat import general_chat
from services.history_service import history_service

chatbot_bp = Blueprint(
    "chatbot",
    __name__
)


@chatbot_bp.route("/chat", methods=["POST"])
def chat():

    try:

        data = request.get_json()

        if not data:

            return jsonify({

                "success": False,

                "message": "No JSON data received."

            }), 400

        question = data.get("question", "").strip()
        pdf_id = data.get("pdf_id")

        if not question:

            return jsonify({

                "success": False,

                "message": "Question is required."

            }), 400

        print("\n========== CHAT REQUEST ==========")
        print("Question :", question)
        print("PDF ID   :", pdf_id)
        print("==================================")

        # =====================================================
        # APP BOT
        # =====================================================

        answer = app_bot.answer(question)

        if answer:

            history_service.add_history(

                activity="Chat",

                title=question,

                pdf_id=pdf_id

            )

            return jsonify({

                "success": True,

                "provider": "App Bot",

                "answer": answer,

                "citations": [],

                "timestamp": ""

            })

        # =====================================================
        # FAQ
        # =====================================================

        answer = faq_service.search(question)

        if answer:

            history_service.add_history(

                activity="FAQ",

                title=question,

                pdf_id=pdf_id

            )

            return jsonify({

                "success": True,

                "provider": "FAQ",

                "answer": answer,

                "citations": [],

                "timestamp": ""

            })

        # =====================================================
        # CHAT WITH PDF
        # =====================================================

        if pdf_id is not None:

            result = chat_with_pdf(

                pdf_id=int(pdf_id),

                question=question

            )

            history_service.add_history(

                activity="PDF Chat",

                title=question,

                pdf_id=int(pdf_id)

            )

            return jsonify({

                "success": True,

                "provider": result.get("provider", "RAG"),

                "answer": result.get("answer", ""),

                "citations": result.get("citations", []),

                "timestamp": result.get("timestamp", "")

            })

        # =====================================================
        # GENERAL AI CHAT
        # =====================================================

        result = general_chat(question)

        history_service.add_history(

            activity="General Chat",

            title=question

        )

        return jsonify({

            "success": True,

            "provider": result.get("provider", "Gemini"),

            "answer": result.get("answer", ""),

            "citations": [],

            "timestamp": result.get("timestamp", "")

        })

    except Exception as e:

        print("\n========== CHAT ERROR ==========")
        print(str(e))
        print("================================")

        return jsonify({

            "success": False,

            "message": str(e)

        }), 500