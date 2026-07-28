const API = "https://ai-book-assistant-production.up.railway.app";

// =========================================
// Page Load
// =========================================

window.onload = function () {

    checkLogin();
    loadFavourites();

};

// =========================================
// Check Login
// =========================================

function checkLogin() {

    const userId = localStorage.getItem("user_id");

    if (!userId) {

        showToast("Please login first.", "warning");

        window.location.href = "login.html";

    }

}

// =========================================
// Add Favourite
// =========================================

async function addFavourite() {

    const userId = localStorage.getItem("user_id");

    const bookId = document.getElementById("bookId").value.trim();
    const title = document.getElementById("title").value.trim();
    const authors = document.getElementById("authors").value.trim();
    const thumbnail = document.getElementById("thumbnail").value.trim();

    if (!bookId || !title) {

        showToast("Book ID and Title are required.", "warning");
        return;

    }

    try {

        showSpinner();

        const response = await fetch(`${API}/favourites`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                user_id: Number(userId),
                book_id: bookId,
                title: title,
                authors: authors,
                thumbnail: thumbnail

            })

        });

        const data = await response.json();

        hideSpinner();

        if (data.success) {

            showToast(data.message, "success");

            clearInputs();

            loadFavourites();

        }

        else {

            showToast(data.message, "error");

        }

    }

    catch (error) {

        console.error(error);

        hideSpinner();

        showToast("Unable to connect to server.", "error");

    }

}

// =========================================
// Load Favourite Books
// =========================================

async function loadFavourites() {

    const userId = localStorage.getItem("user_id");

    const result = document.getElementById("result");

    result.innerHTML = "<p>Loading favourite books...</p>";

    try {

        showSpinner();

        const response = await fetch(

            `${API}/favourites?user_id=${userId}`

        );

        const data = await response.json();

        hideSpinner();

        if (!response.ok || !data.success) {

            result.innerHTML = "<h3>No Favourite Books Found.</h3>";

            return;

        }

        if (data.favourites.length === 0) {

            result.innerHTML = "<h3>No Favourite Books Found.</h3>";

            return;

        }

        let html = "";

        data.favourites.forEach(book => {

            html += `

            <div class="book-card">

                <img

                    src="${book.thumbnail || 'images/default-book.png'}"

                    onerror="this.src='images/default-book.png'">

                <div class="book-info">

                    <h2>${book.title}</h2>

                    <p><b>Author :</b> ${book.authors || "Unknown Author"}</p>

                    <p><b>Book ID :</b> ${book.book_id}</p>

                    <button

                        onclick="deleteFavourite(${book.id})">

                        ❌ Remove Favourite

                    </button>

                </div>

            </div>

            `;

        });

        result.innerHTML = html;

    }

    catch (error) {

        console.error(error);

        hideSpinner();

        result.innerHTML =

            "<h3>Unable to load favourite books.</h3>";

    }

}

// =========================================
// Delete Favourite
// =========================================

async function deleteFavourite(id) {

    if (!confirm("Remove this favourite book?"))

        return;

    try {

        showSpinner();

        const response = await fetch(

            `${API}/favourites/${id}`,

            {

                method: "DELETE"

            }

        );

        const data = await response.json();

        hideSpinner();

        if (data.success) {

            showToast("Favourite removed successfully.", "success");

            loadFavourites();

        }

        else {

            showToast(data.message, "error");

        }

    }

    catch (error) {

        console.error(error);

        hideSpinner();

        showToast("Unable to remove favourite.", "error");

    }

}

// =========================================
// Clear Inputs
// =========================================

function clearInputs() {

    document.getElementById("bookId").value = "";
    document.getElementById("title").value = "";
    document.getElementById("authors").value = "";
    document.getElementById("thumbnail").value = "";

}