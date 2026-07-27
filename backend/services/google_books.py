"""
google_books.py

Google Books Service

Features
--------
✓ Google Books API
✓ Automatic Open Library Fallback
✓ HTTPS Thumbnails
✓ Better Error Handling
"""

import os
import requests

from services.open_library import search_open_library

print("✅ GOOGLE BOOKS FILE LOADED")
print("Running file:", os.path.abspath(__file__))


def search_google_books(query):
    """
    Search books using Google Books API.

    If Google Books fails for any reason,
    automatically search Open Library.
    """

    print("\n===================================")
    print("Searching Google Books...")
    print("Query:", query)
    print("===================================")

    # ------------------------------------------------
    # If you have a Google Books API key,
    # put it here.
    # Leave empty to use Google without a key.
    # ------------------------------------------------

    API_KEY = ""

    url = (
        "https://www.googleapis.com/books/v1/volumes"
        f"?q={query}"
        "&maxResults=20"
    )

    if API_KEY:
        url += f"&key={API_KEY}"

    try:

        response = requests.get(url, timeout=10)

        print("Status Code:", response.status_code)

        # ----------------------------------------
        # Google Error
        # ----------------------------------------

        if response.status_code != 200:

            print("Google Books API Failed")
            print(response.text[:500])

            print("Switching to Open Library...\n")

            return search_open_library(query)

        data = response.json()

        books = []

        for item in data.get("items", []):

            info = item.get("volumeInfo", {})

            image_links = info.get("imageLinks", {})

            thumbnail = image_links.get("thumbnail", "")

            if thumbnail:
                thumbnail = thumbnail.replace(
                    "http://",
                    "https://"
                )

            identifiers = info.get(
                "industryIdentifiers",
                []
            )

            isbn = ""

            if identifiers:
                isbn = identifiers[0].get(
                    "identifier",
                    ""
                )

            books.append({

                "id": item.get("id", ""),

                "title": info.get(
                    "title",
                    "Unknown"
                ),

                "authors": ", ".join(
                    info.get(
                        "authors",
                        ["Unknown"]
                    )
                ),

                "publisher": info.get(
                    "publisher",
                    "Unknown"
                ),

                "publishedDate": info.get(
                    "publishedDate",
                    "Unknown"
                ),

                "description": info.get(
                    "description",
                    "Description unavailable."
                ),

                "rating": info.get(
                    "averageRating",
                    "N/A"
                ),

                "pages": info.get(
                    "pageCount",
                    "N/A"
                ),

                "categories": ", ".join(
                    info.get(
                        "categories",
                        []
                    )
                ),

                "preview": info.get(
                    "previewLink",
                    ""
                ),

                "thumbnail": thumbnail,

                "isbn": isbn

            })

        # ----------------------------------------
        # No Books Found
        # ----------------------------------------

        if len(books) == 0:

            print("Google returned no books.")
            print("Trying Open Library...\n")

            return search_open_library(query)

        print(f"✅ Google Books Success ({len(books)} books)")

        print("First Book:")

        print(books[0])

        return books

    except Exception as e:

        print("\nGoogle Books Exception")
        print(e)

        print("\nSwitching to Open Library...\n")

        return search_open_library(query)