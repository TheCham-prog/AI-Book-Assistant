const API = "https://ai-book-assistant-production.up.railway.app";

// ========================================
// Page Load
// ========================================

document.addEventListener("DOMContentLoaded", () => {

    checkLogin();

    if (localStorage.getItem("uploaded_pdf_id")) {

        loadProgress();

    }

});

// ========================================
// Check Login
// ========================================

function checkLogin() {

    if (!localStorage.getItem("user_id")) {

        window.location.href = "login.html";

    }

}

// ========================================
// Save Reading Progress
// ========================================

async function saveProgress() {

    const userId = localStorage.getItem("user_id");
    const pdfId = localStorage.getItem("uploaded_pdf_id");

    const currentPage = parseInt(
        document.getElementById("currentPage").value
    );

    const totalPages = parseInt(
        document.getElementById("totalPages").value
    );

    const result = document.getElementById("result");

    if (!userId) {

        showToast("Please login first.", "error");
        return;

    }

    if (!pdfId) {

        showToast("Please upload a PDF first.", "error");
        return;

    }

    if (

        isNaN(currentPage) ||
        isNaN(totalPages) ||
        currentPage <= 0 ||
        totalPages <= 0

    ) {

        showToast("Enter valid page numbers.", "error");
        return;

    }

    if (currentPage > totalPages) {

        showToast("Current page cannot exceed total pages.", "error");
        return;

    }

    try {

        showSpinner();

        const response = await fetch(

            `${API}/reading/progress`,

            {

                method: "POST",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify({

                    user_id: Number(userId),

                    pdf_id: Number(pdfId),

                    current_page: currentPage,

                    total_pages: totalPages

                })

            }

        );

        const data = await response.json();

        hideSpinner();

        if (!response.ok || !data.success) {

            showToast(data.message, "error");

            return;

        }

        showToast("Reading progress saved.", "success");

        result.innerHTML = `

            <div class="progress-card">

                <h2>📖 Reading Progress</h2>

                <p><strong>PDF ID:</strong> ${data.pdf_id}</p>

                <p><strong>Current Page:</strong> ${data.current_page}</p>

                <p><strong>Total Pages:</strong> ${data.total_pages}</p>

                <p><strong>${data.percentage}% Completed</strong></p>

                <progress
                    value="${data.percentage}"
                    max="100"
                    style="width:100%;height:22px;">
                </progress>

            </div>

        `;

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        showToast("Server Error", "error");

    }

}

// ========================================
// Load Reading Progress
// ========================================

async function loadProgress() {

    const userId = localStorage.getItem("user_id");
    const pdfId = localStorage.getItem("uploaded_pdf_id");

    const result = document.getElementById("result");

    if (!userId || !pdfId) return;

    try {

        showSpinner();

        const response = await fetch(

            `${API}/reading/progress/${pdfId}?user_id=${userId}`

        );

        const data = await response.json();

        hideSpinner();

        if (!response.ok || !data.success) {

            result.innerHTML =

                `<h3>${data.message}</h3>`;

            return;

        }

        document.getElementById("currentPage").value =
            data.current_page;

        document.getElementById("totalPages").value =
            data.total_pages;

        result.innerHTML = `

            <div class="progress-card">

                <h2>📖 Reading Progress</h2>

                <p><strong>PDF ID:</strong> ${data.pdf_id}</p>

                <p><strong>Current Page:</strong> ${data.current_page}</p>

                <p><strong>Total Pages:</strong> ${data.total_pages}</p>

                <p><strong>${data.percentage}% Completed</strong></p>

                <progress
                    value="${data.percentage}"
                    max="100"
                    style="width:100%;height:22px;">
                </progress>

            </div>

        `;

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        result.innerHTML =

            `<h3>Server Error</h3>`;

    }

}