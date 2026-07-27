// =========================================
// Load Spinner Component
// =========================================

document.addEventListener("DOMContentLoaded", async () => {

    try {

        const response = await fetch("components/loading.html");

        const html = await response.text();

        document.body.insertAdjacentHTML("beforeend", html);

    }
    catch (error) {

        console.error("Unable to load spinner.", error);

    }

});

// =========================================
// Show Spinner
// =========================================

function showSpinner() {

    const spinner = document.getElementById("spinner");

    if (spinner) {

        spinner.style.display = "flex";

    }

}

// =========================================
// Hide Spinner
// =========================================

function hideSpinner() {

    const spinner = document.getElementById("spinner");

    if (spinner) {

        spinner.style.display = "none";

    }

}