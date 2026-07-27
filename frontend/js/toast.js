// =====================================
// Toast Notification
// =====================================

let toastTimeout = null;

function showToast(message, type = "info") {

    let toast = document.getElementById("toast");

    // Create toast if it doesn't exist
    if (!toast) {

        toast = document.createElement("div");

        toast.id = "toast";

        document.body.appendChild(toast);

    }

    // Remove old classes
    toast.className = "";

    // Select icon
    let icon = "";

    switch (type) {

        case "success":

            icon = "✅";

            toast.classList.add("toast-success");

            break;

        case "error":

            icon = "❌";

            toast.classList.add("toast-error");

            break;

        case "warning":

            icon = "⚠️";

            toast.classList.add("toast-warning");

            break;

        default:

            icon = "ℹ️";

            toast.classList.add("toast-info");

    }

    // Toast content
    toast.innerHTML = `

        <span class="toast-icon">${icon}</span>

        <span class="toast-message">${message}</span>

    `;

    // Show toast
    toast.classList.add("show");

    // Clear previous timeout
    if (toastTimeout) {

        clearTimeout(toastTimeout);

    }

    // Hide after 3 seconds
    toastTimeout = setTimeout(() => {

        toast.classList.remove("show");

    }, 3000);

}