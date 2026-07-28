const API = "https://ai-book-assistant-production.up.railway.app";

// =====================================
// Page Load
// =====================================

document.addEventListener("DOMContentLoaded", () => {

    const userId = localStorage.getItem("user_id");

    if (!userId) {
        window.location.href = "login.html";
        return;
    }

    loadNotes();

});

// =====================================
// Add Note
// =====================================

async function addNote() {

    const userId = localStorage.getItem("user_id");
    const pdfId = localStorage.getItem("uploaded_pdf_id");

    if (!userId) {
        showToast("Please login first", "error");
        return;
    }

    if (!pdfId) {
        showToast("Upload/Open a PDF first", "error");
        return;
    }

    const pageNumber = parseInt(
        document.getElementById("pageNumber").value
    );

    const note = document
        .getElementById("note")
        .value
        .trim();

    if (isNaN(pageNumber) || pageNumber <= 0) {
        showToast("Enter valid page number", "error");
        return;
    }

    if (note === "") {
        showToast("Please enter a note", "error");
        return;
    }

    try {

        showSpinner();

        const response = await fetch(`${API}/notes`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                user_id: Number(userId),

                pdf_id: Number(pdfId),

                page_number: pageNumber,

                note: note

            })

        });

        const data = await response.json();

        hideSpinner();

        if (!response.ok || !data.success) {

            showToast(data.message || "Unable to save note", "error");
            return;

        }

        showToast("Note Added Successfully", "success");

        document.getElementById("note").value = "";

        loadNotes();

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        showToast("Server Error", "error");

    }

}

// =====================================
// Load Notes
// =====================================

async function loadNotes() {

    const userId = localStorage.getItem("user_id");
    const pdfId = localStorage.getItem("uploaded_pdf_id");

    const container =
        document.getElementById("notesContainer");

    if (!container) return;

    if (!userId || !pdfId) {

        container.innerHTML =
            "<h3>No PDF Selected</h3>";

        return;

    }

    try {

        showSpinner();

        const response = await fetch(

            `${API}/notes/${pdfId}?user_id=${userId}`

        );

        const data = await response.json();

        hideSpinner();

        if (!response.ok || !data.success) {

            container.innerHTML =
                `<h3>${data.message}</h3>`;

            return;

        }

        if (data.notes.length === 0) {

            container.innerHTML =
                "<h3>No Notes Available</h3>";

            return;

        }

        let html = "";

        data.notes.forEach(item => {

            const safeNote = item.note
                .replace(/\\/g, "\\\\")
                .replace(/`/g, "\\`")
                .replace(/\$/g, "\\$");

            html += `

            <div class="note-card">

                <h3>📄 Page ${item.page_number}</h3>

                <p>${item.note}</p>

                <small>${item.created_at}</small>

                <br><br>

                <button onclick="editNote(${item.id}, \`${safeNote}\`)">

                    ✏ Edit

                </button>

                <button class="delete-btn"

                    onclick="deleteNote(${item.id})">

                    🗑 Delete

                </button>

            </div>

            `;

        });

        container.innerHTML = html;

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        container.innerHTML =
            "<h3>Unable to load notes.</h3>";

    }

}

// =====================================
// Edit Note
// =====================================

async function editNote(noteId, oldNote) {

    const newNote =
        prompt("Edit Note", oldNote);

    if (newNote === null) return;

    if (newNote.trim() === "") {

        showToast("Note cannot be empty", "error");

        return;

    }

    try {

        showSpinner();

        const response = await fetch(

            `${API}/notes/${noteId}`,

            {

                method: "PUT",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify({

                    note: newNote.trim()

                })

            }

        );

        const data = await response.json();

        hideSpinner();

        if (!response.ok || !data.success) {

            showToast(data.message, "error");

            return;

        }

        showToast("Note Updated", "success");

        loadNotes();

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        showToast("Server Error", "error");

    }

}

// =====================================
// Delete Note
// =====================================

async function deleteNote(noteId) {

    if (!confirm("Delete this note?"))
        return;

    try {

        showSpinner();

        const response = await fetch(

            `${API}/notes/${noteId}`,

            {

                method: "DELETE"

            }

        );

        const data = await response.json();

        hideSpinner();

        if (!response.ok || !data.success) {

            showToast(data.message, "error");

            return;

        }

        showToast("Note Deleted", "success");

        loadNotes();

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        showToast("Server Error", "error");

    }

}