console.log("upload.js loaded");

const API = "https://ai-book-assistant-production.up.railway.app";

// ======================================
// Upload PDF
// ======================================

async function uploadPDF() {

    const fileInput = document.getElementById("pdfFile");
    const status = document.getElementById("uploadStatus");
    const uploadButton = document.getElementById("uploadButton");

    if (!fileInput || !status || !uploadButton) {

        console.error("Required HTML elements not found.");

        return;

    }

    // -----------------------------
    // Validation
    // -----------------------------

    if (fileInput.files.length === 0) {

        showToast("Please select a PDF file.", "warning");

        return;

    }

    const file = fileInput.files[0];

    if (file.type !== "application/pdf") {

        showToast("Only PDF files are allowed.", "error");

        return;

    }

    // Optional: Max file size (50 MB)

    if (file.size > 50 * 1024 * 1024) {

        showToast("PDF must be smaller than 50 MB.", "warning");

        return;

    }

    // -----------------------------
    // Form Data
    // -----------------------------

    const formData = new FormData();

    formData.append("pdf", file);

    uploadButton.disabled = true;

    status.innerHTML = "<p>⏳ Uploading PDF...</p>";

    try {

        showSpinner();

        const response = await fetch(

            `${API}/upload`,

            {

                method: "POST",

                body: formData

            }

        );

        const data = await response.json();

        hideSpinner();

        uploadButton.disabled = false;

        if (!response.ok || !data.success) {

            status.innerHTML = `

                <p style="color:red;">

                    ❌ ${data.message || "Upload failed."}

                </p>

            `;

            showToast(

                data.message || "Upload failed.",

                "error"

            );

            return;

        }

        // -----------------------------
        // Save PDF Information
        // -----------------------------

        localStorage.setItem(

            "uploaded_pdf_id",

            data.pdf_id

        );

        localStorage.setItem(

            "uploaded_pdf",

            data.filename

        );

        localStorage.setItem(

            "uploaded_pdf_pages",

            data.pages

        );

        localStorage.setItem(

            "uploaded_pdf_chunks",

            data.chunks_created

        );

        // -----------------------------
        // Success UI
        // -----------------------------

        status.innerHTML = `

            <div class="upload-success">

                <h3>✅ PDF Uploaded Successfully</h3>

                <p><strong>Filename:</strong> ${data.filename}</p>

                <p><strong>PDF ID:</strong> ${data.pdf_id}</p>

                <p><strong>Total Pages:</strong> ${data.pages}</p>

                <p><strong>Total Chunks:</strong> ${data.chunks_created}</p>

                <br>

                <button onclick="openPDF()">

                    📖 Open PDF

                </button>

            </div>

        `;

        fileInput.value = "";

        showToast(

            "PDF uploaded successfully.",

            "success"

        );

        console.log("Upload Response:", data);

    }

    catch (error) {

        hideSpinner();

        uploadButton.disabled = false;

        console.error(error);

        status.innerHTML = `

            <p style="color:red;">

                ❌ Unable to connect to Flask server.

            </p>

        `;

        showToast(

            "Server connection failed.",

            "error"

        );

    }

}

// ======================================
// Open Uploaded PDF
// ======================================

function openPDF() {

    const pdfId = localStorage.getItem("uploaded_pdf_id");

    const filename = localStorage.getItem("uploaded_pdf");

    if (!pdfId || !filename) {

        showToast("No uploaded PDF found.", "warning");

        return;

    }

    window.location.href =

        `pdf_viewer.html?id=${pdfId}&file=${encodeURIComponent(filename)}`;

}