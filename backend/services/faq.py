import json
import os

BASE_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

FAQ_FILE = os.path.join(
    BASE_DIR,
    "data",
    "faq.json"
)


class FAQService:

    def __init__(self):

        with open(
            FAQ_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            self.faqs = json.load(file)

    def search(self, question):

        question = question.lower()

        for faq in self.faqs:

            if faq["question"].lower() in question:

                return faq["answer"]

        return None


faq_service = FAQService()