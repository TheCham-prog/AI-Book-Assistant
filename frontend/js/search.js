console.log("search.js loaded");

const API = "https://ai-book-assistant-production.up.railway.app";

// ======================================
// Search Books
// ======================================

async function searchBook() {

    const query = document
        .getElementById("search")
        .value
        .trim();

    const results =
        document.getElementById("results");

    if (query === "") {

        showToast("Please enter a book name.", "error");

        return;

    }

    results.innerHTML = "";

    try {

        showSpinner();

        const response = await fetch(

            `${API}/search?q=${encodeURIComponent(query)}`

        );

        const data = await response.json();

        hideSpinner();

        const books = data.books || [];

        if (!response.ok || books.length === 0) {

            results.innerHTML = `

                <h2 style="text-align:center;">

                    No books found.

                </h2>

            `;

            return;

        }

        let html = "";

        books.forEach(book => {

            const image =

                book.thumbnail ||

                "images/default-book.png";

            html += `

            <div class="book-card">

                <img

                    src="${image}"

                    class="book-image"

                    onerror="this.src='images/default-book.png'">

                <div class="book-info">

                    <h2>${book.title || "Untitled"}</h2>

                    <p>

                        <strong>Author:</strong>

                        ${book.authors || "Unknown"}

                    </p>

                    <p>

                        <strong>Publisher:</strong>

                        ${book.publisher || "Unknown"}

                    </p>

                    <p>

                        <strong>Published:</strong>

                        ${book.publishedDate || "-"}

                    </p>

                    <p>

                        <strong>Pages:</strong>

                        ${book.pages || "N/A"}

                    </p>

                    <p>

                        <strong>Rating:</strong>

                        ${book.rating || "N/A"}

                    </p>

                    <p>

                        <strong>Category:</strong>

                        ${book.categories || "General"}

                    </p>

                    <p>

                        ${book.description

                            ? book.description.substring(0,250)+"..."

                            : "No description available."}

                    </p>

                    <div class="book-buttons">

                        ${

                            book.preview

                            ?

                            `<button onclick="previewBook('${book.preview}')">

                                📖 Preview

                            </button>`

                            :

                            ""

                        }

                        ${

                            book.download

                            ?

                            `<button onclick="downloadBook('${book.download}')">

                                ⬇ Download

                            </button>`

                            :

                            ""

                        }

                        <button

                            onclick="saveFavourite(

                                '${book.google_id || book.id || ""}',

                                ${JSON.stringify(book.title || "")},

                                ${JSON.stringify(book.authors || "")},

                                ${JSON.stringify(book.thumbnail || "")}

                            )">

                            ❤️ Favourite

                        </button>

                    </div>

                </div>

            </div>

            `;

        });

        results.innerHTML = html;

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        results.innerHTML = `

            <h2 style="color:red;text-align:center;">

                Unable to connect to server.

            </h2>

        `;

    }

}

// ======================================
// Save Favourite
// ======================================

async function saveFavourite(

    bookId,

    title,

    authors,

    thumbnail

) {

    const userId = localStorage.getItem("user_id");

    if (!userId) {

        showToast("Please login first.", "error");

        window.location.href = "login.html";

        return;

    }

    try {

        showSpinner();

        const response = await fetch(

            `${API}/favourites`,

            {

                method: "POST",

                headers: {

                    "Content-Type":"application/json"

                },

                body: JSON.stringify({

                    user_id:Number(userId),

                    book_id:bookId,

                    title:title,

                    authors:authors,

                    thumbnail:thumbnail

                })

            }

        );

        const data = await response.json();

        hideSpinner();

        showToast(

            data.message,

            data.success ? "success" : "error"

        );

    }

    catch(error){

        hideSpinner();

        console.error(error);

        showToast("Server Error","error");

    }

}

// ======================================
// Preview
// ======================================

function previewBook(url){

    if(!url){

        showToast("Preview not available.","error");

        return;

    }

    window.open(url,"_blank");

}

// ======================================
// Download
// ======================================

function downloadBook(url){

    if(!url){

        showToast("Download not available.","error");

        return;

    }

    window.open(url,"_blank");

}

// ======================================
// Search on Enter Key
// ======================================

document.addEventListener("DOMContentLoaded",()=>{

    const search=document.getElementById("search");

    if(search){

        search.addEventListener("keypress",function(e){

            if(e.key==="Enter"){

                searchBook();

            }

        });

    }

});