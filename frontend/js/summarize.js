console.log("summarize.js loaded");

const API = "https://ai-book-assistant-production.up.railway.app";

// =====================================
// Common Summary Function
// =====================================

async function generateSummary(endpoint, payload, title) {

    const summaryDiv =
        document.getElementById("summary");

    summaryDiv.innerHTML = `

        <h3>

            ⏳ Generating ${title}...

        </h3>

    `;

    try {

        showSpinner();

        const response = await fetch(

            `${API}${endpoint}`,

            {

                method: "POST",

                headers: {

                    "Content-Type":"application/json"

                },

                body: JSON.stringify(payload)

            }

        );

        const data = await response.json();

        hideSpinner();

        console.log(data);

        if (!response.ok || !data.success) {

            summaryDiv.innerHTML = `

                <h3 style="color:red;">

                    ${data.message || "Unable to generate summary."}

                </h3>

            `;

            showToast(data.message || "Summary failed.", "error");

            return;

        }

        summaryDiv.innerHTML = `

            <h2>${title}</h2>

            <hr>

            <div class="summary-content">

                ${data.summary}

            </div>

        `;

        showToast("Summary generated successfully.", "success");

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        summaryDiv.innerHTML = `

            <h3 style="color:red;">

                Unable to connect to Flask server.

            </h3>

        `;

        showToast("Server Error", "error");

    }

}

// =====================================
// Complete Book Summary
// =====================================

async function summarizeBook() {

    const filename =
        localStorage.getItem("uploaded_pdf");

    if (!filename) {

        showToast("Please upload a PDF first.", "error");

        return;

    }

    generateSummary(

        "/summarize",

        {

            filename: filename

        },

        "📖 Complete Book Summary"

    );

}

// =====================================
// Page Summary
// =====================================

async function pageSummary() {

    const filename =
        localStorage.getItem("uploaded_pdf");

    if (!filename) {

        showToast("Please upload a PDF first.", "error");

        return;

    }

    const page = prompt("Enter Page Number");

    if (!page) return;

    if (isNaN(page) || Number(page) <= 0) {

        showToast("Invalid page number.", "error");

        return;

    }

    generateSummary(

        "/page-summary",

        {

            filename: filename,

            page: Number(page)

        },

        `📄 Page ${page} Summary`

    );

}

// =====================================
// Chapter Summary
// =====================================

async function chapterSummary() {

    const filename =
        localStorage.getItem("uploaded_pdf");

    if (!filename) {

        showToast("Please upload a PDF first.", "error");

        return;

    }

    const start = prompt("Enter Starting Page");

    if (!start) return;

    const end = prompt("Enter Ending Page");

    if (!end) return;

    if (

        isNaN(start) ||

        isNaN(end) ||

        Number(start) <= 0 ||

        Number(end) < Number(start)

    ) {

        showToast("Invalid page range.", "error");

        return;

    }

    generateSummary(

        "/chapter-summary",

        {

            filename: filename,

            start: Number(start),

            end: Number(end)

        },

        `📚 Chapter Summary (Pages ${start}-${end})`

    );

}