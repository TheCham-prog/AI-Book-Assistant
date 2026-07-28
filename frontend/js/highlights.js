const API = "https://ai-book-assistant-production.up.railway.app";

// ======================================
// Page Load
// ======================================

window.onload = function () {

    checkLogin();
    loadHighlights();

};

// ======================================
// Check Login
// ======================================

function checkLogin() {

    const userId = localStorage.getItem("user_id");

    if (!userId) {

        showToast("Please login first.","warning");

        window.location.href = "login.html";

    }

}

// ======================================
// Save Highlight
// ======================================

async function saveHighlight() {

    const userId = localStorage.getItem("user_id");
    const pdfId = localStorage.getItem("uploaded_pdf_id");

    if (!pdfId) {

        showToast("Please upload a PDF first.","warning");
        return;

    }

    const pageNumber = parseInt(
        document.getElementById("pageNumber").value
    );

    const highlightedText = document
        .getElementById("selectedText")
        .value
        .trim();

    const color =
        document.getElementById("color").value;

    if (isNaN(pageNumber) || pageNumber <= 0) {

        showToast("Enter a valid page number.","warning");
        return;

    }

    if (highlightedText === "") {

        showToast("Enter highlighted text.","warning");
        return;

    }

    try {

        showSpinner();

        const response = await fetch(

            `${API}/highlights`,

            {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({

                    user_id: Number(userId),

                    pdf_id: Number(pdfId),

                    page_number: pageNumber,

                    highlighted_text: highlightedText,

                    color: color

                })

            }

        );

        const data = await response.json();

        hideSpinner();

        if (!response.ok || !data.success) {

            showToast(data.message,"error");
            return;

        }

        showToast("Highlight saved successfully.","success");

        document.getElementById("pageNumber").value = "";
        document.getElementById("selectedText").value = "";
        document.getElementById("color").value = "#ffff00";

        loadHighlights();

    }

    catch(error){

        console.error(error);

        hideSpinner();

        showToast("Unable to save highlight.","error");

    }

}

// ======================================
// Load Highlights
// ======================================

async function loadHighlights() {

    const userId = localStorage.getItem("user_id");
    const pdfId = localStorage.getItem("uploaded_pdf_id");

    const result = document.getElementById("result");

    if (!pdfId) {

        result.innerHTML = "<h3>No PDF Uploaded.</h3>";
        return;

    }

    result.innerHTML = "<p>Loading Highlights...</p>";

    try {

        showSpinner();

        const response = await fetch(

            `${API}/highlights/${pdfId}?user_id=${userId}`

        );

        const data = await response.json();

        hideSpinner();

        if (!response.ok || !data.success) {

            result.innerHTML =
                `<h3>${data.message}</h3>`;

            return;

        }

        if (data.highlights.length === 0) {

            result.innerHTML =
                "<h3>No Highlights Found</h3>";

            return;

        }

        let html = "<h2>📖 Saved Highlights</h2>";

        data.highlights.forEach(h => {

            html += `

            <div class="highlight-card"

                 style="
                    border-left:8px solid ${h.color};
                    background:#ffffff;
                    padding:15px;
                    margin:15px 0;
                    border-radius:8px;
                    box-shadow:0 2px 8px rgba(0,0,0,.1);
                 ">

                <p><strong>Page :</strong> ${h.page_number}</p>

                <p><strong>Colour :</strong>

                    <span style="color:${h.color};font-weight:bold;">

                        ${h.color}

                    </span>

                </p>

                <p>${h.highlighted_text}</p>

                <small>${h.created_at}</small>

                <br><br>

                <button onclick="deleteHighlight(${h.id})">

                    🗑 Delete

                </button>

            </div>

            `;

        });

        result.innerHTML = html;

    }

    catch(error){

        console.error(error);

        hideSpinner();

        result.innerHTML =

            "<h3>Unable to load highlights.</h3>";

    }

}

// ======================================
// Delete Highlight
// ======================================

async function deleteHighlight(highlightId){

    if(!confirm("Delete this highlight?"))

        return;

    try{

        showSpinner();

        const response=await fetch(

            `${API}/highlights/${highlightId}`,

            {

                method:"DELETE"

            }

        );

        const data=await response.json();

        hideSpinner();

        if(!response.ok || !data.success){

            showToast(data.message,"error");
            return;

        }

        showToast("Highlight deleted.","success");

        loadHighlights();

    }

    catch(error){

        console.error(error);

        hideSpinner();

        showToast("Unable to delete highlight.","error");

    }

}