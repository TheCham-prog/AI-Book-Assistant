from database import db
from models import Note
from services.history_service import history_service


class NotesService:

    # =====================================================
    # Add Note
    # =====================================================

    def add_note(
        self,
        user_id,
        pdf_id,
        page_number,
        note
    ):

        try:

            user_id = int(user_id)
            pdf_id = int(pdf_id)
            page_number = int(page_number)

            note = str(note).strip()

            if note == "":

                return {

                    "success": False,

                    "message": "Note cannot be empty."

                }

            new_note = Note(

                user_id=user_id,

                pdf_id=pdf_id,

                page_number=page_number,

                note=note

            )

            db.session.add(new_note)

            db.session.commit()

            try:

                history_service.add_history(

                    user_id=user_id,

                    activity="Note Added",

                    title=f"Page {page_number}",

                    pdf_id=pdf_id,

                    page_number=page_number

                )

            except Exception:

                pass

            return {

                "success": True,

                "message": "Note added successfully.",

                "note": self.serialize(new_note)

            }

        except Exception as e:

            db.session.rollback()

            return {

                "success": False,

                "message": str(e)

            }

    # =====================================================
    # Get Notes
    # =====================================================

    def get_notes(
        self,
        user_id,
        pdf_id
    ):

        try:

            user_id = int(user_id)
            pdf_id = int(pdf_id)

            notes = Note.query.filter_by(

                user_id=user_id,

                pdf_id=pdf_id

            ).order_by(

                Note.page_number.asc(),

                Note.created_at.asc()

            ).all()

            return [

                self.serialize(n)

                for n in notes

            ]

        except Exception as e:

            print(e)

            return []

    # =====================================================
    # Update Note
    # =====================================================

    def update_note(
        self,
        note_id,
        note_text
    ):

        try:

            note_text = str(note_text).strip()

            if note_text == "":

                return None

            note = db.session.get(

                Note,

                int(note_id)

            )

            if note is None:

                return None

            note.note = note_text

            db.session.commit()

            try:

                history_service.add_history(

                    user_id=note.user_id,

                    activity="Note Updated",

                    title=f"Page {note.page_number}",

                    pdf_id=note.pdf_id,

                    page_number=note.page_number

                )

            except Exception:

                pass

            return self.serialize(note)

        except Exception as e:

            db.session.rollback()

            print(e)

            return None

    # =====================================================
    # Delete Note
    # =====================================================

    def delete_note(
        self,
        note_id
    ):

        try:

            note = db.session.get(

                Note,

                int(note_id)

            )

            if note is None:

                return False

            try:

                history_service.add_history(

                    user_id=note.user_id,

                    activity="Note Deleted",

                    title=f"Page {note.page_number}",

                    pdf_id=note.pdf_id,

                    page_number=note.page_number

                )

            except Exception:

                pass

            db.session.delete(note)

            db.session.commit()

            return True

        except Exception as e:

            db.session.rollback()

            print(e)

            return False

    # =====================================================
    # Serialize
    # =====================================================

    def serialize(self, note):

        return {

            "id": note.id,

            "user_id": note.user_id,

            "pdf_id": note.pdf_id,

            "page_number": note.page_number,

            "note": note.note,

            "created_at": note.created_at.strftime(
                "%d-%m-%Y %H:%M:%S"
            ) if note.created_at else None,

            "updated_at": note.updated_at.strftime(
                "%d-%m-%Y %H:%M:%S"
            ) if note.updated_at else None

        }


# =====================================================
# Global Service Object
# =====================================================

notes_service = NotesService()