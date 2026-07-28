const API = "https://ai-book-assistant-production.up.railway.app";

// =====================================
// Load History
// =====================================
async function loadHistory() {

    const historyList = document.getElementById("historyList");

    if (!historyList) return;

    const userId = localStorage.getItem("user_id");

    if (!userId) {
        historyList.innerHTML = "<p>Please login first.</p>";
        return;
    }

    historyList.innerHTML = "<p>Loading history...</p>";

    try {

        showSpinner();

        const response = await fetch(
            `${API}/history?user_id=${userId}`
        );

        const data = await response.json();

        hideSpinner();

        if (!response.ok || !data.success) {

            historyList.innerHTML =
                `<p>${data.message || "Unable to load history."}</p>`;

            return;
        }

        if (data.history.length === 0) {

            historyList.innerHTML =
                "<p>No history found.</p>";

            return;
        }

        let html = "";

        data.history.forEach(item => {

            html += `

            <div class="book-card">

                <div class="book-info">

                    <h3>${item.activity}</h3>

                    <p><b>Title:</b> ${item.title || "-"}</p>

                    <p><b>PDF ID:</b> ${item.pdf_id || "-"}</p>

                    <p><b>Page:</b> ${item.page_number || "-"}</p>

                    <small>${item.created_at}</small>

                </div>

            </div>

            `;

        });

        historyList.innerHTML = html;

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        historyList.innerHTML =
            "<p>Unable to connect to server.</p>";
    }

}

// =====================================
// Clear History
// =====================================
async function clearHistory() {

    const userId = localStorage.getItem("user_id");

    if (!userId) {

        alert("Please login first.");

        return;
    }

    if (!confirm("Are you sure you want to clear history?")) {

        return;
    }

    try {

        showSpinner();

        const response = await fetch(

            `${API}/history`,

            {

                method: "DELETE",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    user_id: parseInt(userId)
                })

            }

        );

        const data = await response.json();

        hideSpinner();

        if (response.ok && data.success) {

            showToast("History cleared successfully!", "success");

            loadHistory();

        } else {

            showToast(data.message, "error");

        }

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        showToast("Server Error", "error");

    }

}

// =====================================
// Auto Load
// =====================================
window.onload = function () {

    loadHistory();

};