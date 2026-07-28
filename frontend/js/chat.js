const CHAT_URL = "https://ai-book-assistant-production.up.railway.app";

// ==========================================
// Ask AI
// ==========================================

async function askAI() {

    const question = document
        .getElementById("question")
        .value
        .trim();

    const output = document.getElementById("chatResponse");

    // PDF ID saved after upload
    const pdfId = localStorage.getItem("uploaded_pdf_id");

    if (question === "") {

        showToast("Please enter your question.","warning");
        return;

    }

    if (!pdfId) {

        showToast("Please upload a PDF first.","warning");
        return;

    }

    output.innerHTML = "<p>🤖 AI is thinking...</p>";

    try {

        showSpinner();

        const response = await fetch(CHAT_URL, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                question: question,
                pdf_id: Number(pdfId)

            })

        });

        const data = await response.json();

        hideSpinner();

        if (!response.ok || !data.success) {

            showToast(data.message || "Unable to get response.","error");

            output.innerHTML = `
                <div class="error-box">
                    <h3>❌ Error</h3>
                    <p>${data.message || "Unknown error."}</p>
                </div>
            `;

            return;

        }

        showToast("Answer Generated Successfully","success");

        let html = `

            <div class="chat-answer">

                <h2>🤖 AI Answer</h2>

                <p>${data.answer}</p>

        `;

        if (data.provider) {

            html += `

                <hr>

                <p>

                    <strong>Provider :</strong>

                    ${data.provider}

                </p>

            `;

        }

        if (data.timestamp) {

            html += `

                <p>

                    <strong>Generated :</strong>

                    ${data.timestamp}

                </p>

            `;

        }

        if (

            data.citations &&
            Array.isArray(data.citations) &&
            data.citations.length > 0

        ) {

            html += "<hr>";

            html += "<h3>📚 Sources Used</h3>";

            data.citations.forEach(citation => {

                html += `

                    <div class="citation-card">

                        <p>

                            <strong>Page :</strong>

                            ${citation.page_number}

                        </p>

                        <p>

                            <strong>Chunk :</strong>

                            ${citation.chunk_number}

                        </p>

                    </div>

                `;

            });

        }

        html += "</div>";

        output.innerHTML = html;

    }

    catch (error) {

        console.error(error);

        hideSpinner();

        showToast("Unable to connect to Flask server.","error");

        output.innerHTML = `

            <div class="error-box">

                <h3>❌ Server Error</h3>

                <p>Could not connect to Flask Backend.</p>

            </div>

        `;

    }

}