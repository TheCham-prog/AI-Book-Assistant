const API ="https://ai-book-assistant-production.up.railway.app";

// =========================================
// Recommend Books
// =========================================

async function recommendBook() {

    const title = document
        .getElementById("bookTitle")
        .value
        .trim();

    const result = document.getElementById(
        "recommendationResult"
    );

    if (title === "") {

        showToast("Please enter a book name.", "error");

        return;

    }

    result.innerHTML = `
        <h3 style="text-align:center;">
            Finding recommendations...
        </h3>
    `;

    try {

        showSpinner();

        const response = await fetch(

            `${API}/recommend?title=${encodeURIComponent(title)}`

        );

        const data = await response.json();

        hideSpinner();

        console.log(data);

        if (!response.ok || !data.success) {

            result.innerHTML = `
                <h3 style="color:red;text-align:center;">
                    ${data.message || "No recommendations found."}
                </h3>
            `;

            return;

        }

        if (!data.books || data.books.length === 0) {

            result.innerHTML = `
                <h3 style="text-align:center;">
                    No books found.
                </h3>
            `;

            return;

        }

        let html = '<div class="recommend-grid">';

        data.books.forEach(book => {

            html += `

            <div class="recommend-card">

                <img
                    src="${book.thumbnail || 'images/default-book.png'}"
                    onerror="this.src='images/default-book.png'">

                <div class="recommend-content">

                    <h2>${book.title}</h2>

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

                        <strong>Category:</strong>

                        ${book.categories || "-"}

                    </p>

                    <p>

                        ${book.description
                            ? book.description.substring(0, 250) + "..."
                            : "No description available."}

                    </p>

                    ${
                        book.previewLink
                        ?

                        `<a href="${book.previewLink}"
                            target="_blank">

                            <button>

                                📖 Read More

                            </button>

                        </a>`

                        :

                        ""

                    }

                </div>

            </div>

            `;

        });

        html += "</div>";

        result.innerHTML = html;

        showToast("Recommendations loaded.", "success");

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        result.innerHTML = `
            <h3 style="color:red;text-align:center;">
                Unable to connect to server.
            </h3>
        `;

        showToast("Server Error", "error");

    }

}

// =========================================
// Search on Enter
// =========================================

document.addEventListener("DOMContentLoaded", () => {

    const input = document.getElementById("bookTitle");

    if (input) {

        input.addEventListener("keypress", function(e){

            if(e.key==="Enter"){

                recommendBook();

            }

        });

    }

});