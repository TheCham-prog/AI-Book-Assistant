"""
Open Library Service

Features
--------
✓ Search Books
✓ Author Search
✓ Genre Search
✓ Cover Images
✓ Debug Logs
"""

import requests
from urllib.parse import quote


def search_open_library(query):

    print("\n========== OPEN LIBRARY ==========")
    print("Query:", query)
    print("=================================")

    url = (
        "https://openlibrary.org/search.json?q="
        + quote(query)
        + "&limit=20"
    )

    try:

        response = requests.get(
            url,
            timeout=10
        )

        print("Status Code:", response.status_code)

        if response.status_code != 200:

            print("Open Library Request Failed")

            return []

        data = response.json()

        docs = data.get("docs", [])

        print("Results Found:", len(docs))

        books = []

        for doc in docs:

            cover = ""

            if doc.get("cover_i"):

                cover = (
                    "https://covers.openlibrary.org/b/id/"
                    f"{doc['cover_i']}-L.jpg"
                )

            books.append({

                "id": doc.get("key", ""),

                "title": doc.get(
                    "title",
                    "Unknown"
                ),

                "authors": ", ".join(
                    doc.get(
                        "author_name",
                        ["Unknown"]
                    )
                ),

                "publisher": ", ".join(
                    doc.get(
                        "publisher",
                        ["Unknown"]
                    )[:3]
                ),

                "publishedDate": str(
                    doc.get(
                        "first_publish_year",
                        "Unknown"
                    )
                ),

                "description":
                    "Description not available in Open Library.",

                "rating": "N/A",

                "pages": "N/A",

                "categories": ", ".join(
                    doc.get(
                        "subject",
                        []
                    )[:5]
                ),

                "isbn": ", ".join(
                    doc.get(
                        "isbn",
                        []
                    )[:1]
                ),

                "thumbnail": cover,

                "preview": ""

            })

        print("Open Library Success:", len(books))

        if books:

            print("First Book:")
            print(books[0]["title"])

        print("=================================\n")

        return books

    except Exception as e:

        print("Open Library Error:", e)

        return []