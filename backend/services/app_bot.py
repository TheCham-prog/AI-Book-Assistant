class AppBot:

    def answer(self, question):

        q = question.lower()

        if "upload" in q:

            return (
                "Go to Upload PDF, choose a PDF and click Upload."
            )

        if "chat pdf" in q:

            return (
                "Upload a PDF first, then ask questions from the Chat section."
            )

        if "citation" in q:

            return (
                "Every answer shows the page and chunk from which it was retrieved."
            )

        if "faiss" in q:

            return (
                "FAISS stores vector embeddings for semantic search."
            )

        return None


app_bot = AppBot()