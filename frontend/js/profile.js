const API = "https://ai-book-assistant-production.up.railway.app";

// ======================================
// Page Load
// ======================================

document.addEventListener("DOMContentLoaded", () => {

    checkLogin();

    loadProfile();

    loadStatistics();

});

// ======================================
// Check Login
// ======================================

function checkLogin() {

    const userId = localStorage.getItem("user_id");

    if (!userId) {

        window.location.href = "login.html";

    }

}

// ======================================
// Load Profile
// ======================================

async function loadProfile() {

    const userId = localStorage.getItem("user_id");

    try {

        showSpinner();

        const response = await fetch(

            `${API}/profile?user_id=${userId}`

        );

        const data = await response.json();

        hideSpinner();

        if (!response.ok || !data.success) {

            showToast(data.message || "Unable to load profile", "error");

            return;

        }

        document.getElementById("name").textContent =
            data.user.name;

        document.getElementById("email").textContent =
            data.user.email;

        document.getElementById("joined").textContent =
            data.user.created_at;

        document.getElementById("profileImage").src =

            data.user.profile_image

            ? `${API}/uploads/profile/${data.user.profile_image}?t=${Date.now()}`

            : `${API}/uploads/profile/default.png`;

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        showToast("Unable to load profile", "error");

    }

}

// ======================================
// Dashboard Statistics
// ======================================

async function loadStatistics() {

    const userId = localStorage.getItem("user_id");

    try {

        const response = await fetch(

            `${API}/dashboard?user_id=${userId}`

        );

        const data = await response.json();

        if (!response.ok || !data.success) return;

        document.getElementById("books").textContent =
            data.statistics.books || 0;

        document.getElementById("pdfs").textContent =
            data.statistics.pdfs || 0;

        document.getElementById("notes").textContent =
            data.statistics.notes || 0;

        document.getElementById("highlights").textContent =
            data.statistics.highlights || 0;

        document.getElementById("chunks").textContent =
            data.statistics.chunks || 0;

        document.getElementById("favourites").textContent =
            data.statistics.favourites || 0;

    }

    catch (error) {

        console.error(error);

    }

}

// ======================================
// Edit Profile
// ======================================

async function editProfile() {

    const newName = prompt("Enter new name");

    if (!newName || newName.trim() === "")
        return;

    const userId = localStorage.getItem("user_id");

    try {

        showSpinner();

        const response = await fetch(

            `${API}/profile`,

            {

                method: "PUT",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify({

                    user_id: Number(userId),

                    name: newName.trim()

                })

            }

        );

        const data = await response.json();

        hideSpinner();

        showToast(data.message, data.success ? "success" : "error");

        if (data.success) {

            localStorage.setItem("user_name", newName.trim());

            loadProfile();

        }

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        showToast("Server Error", "error");

    }

}

// ======================================
// Change Password
// ======================================

async function changePassword() {

    const oldPassword = prompt("Enter old password");

    if (!oldPassword) return;

    const newPassword = prompt("Enter new password");

    if (!newPassword) return;

    if (newPassword.length < 6) {

        showToast("Password must be at least 6 characters", "error");

        return;

    }

    const userId = localStorage.getItem("user_id");

    try {

        showSpinner();

        const response = await fetch(

            `${API}/change-password`,

            {

                method: "PUT",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify({

                    user_id: Number(userId),

                    old_password: oldPassword,

                    new_password: newPassword

                })

            }

        );

        const data = await response.json();

        hideSpinner();

        showToast(data.message, data.success ? "success" : "error");

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        showToast("Server Error", "error");

    }

}

// ======================================
// Upload Profile Picture
// ======================================

async function uploadProfilePicture() {

    const userId = localStorage.getItem("user_id");

    const imageInput = document.getElementById("imageFile");

    if (imageInput.files.length === 0) {

        showToast("Please choose an image", "error");

        return;

    }

    const formData = new FormData();

    formData.append("user_id", userId);

    formData.append("image", imageInput.files[0]);

    try {

        showSpinner();

        const response = await fetch(

            `${API}/profile/upload`,

            {

                method: "POST",

                body: formData

            }

        );

        const data = await response.json();

        hideSpinner();

        showToast(data.message, data.success ? "success" : "error");

        if (data.success) {

            document.getElementById("profileImage").src =

                `${API}/uploads/profile/${data.image}?t=${Date.now()}`;

        }

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        showToast("Upload Failed", "error");

    }

}

// ======================================
// Logout
// ======================================

function logout() {

    if (!confirm("Logout from AI Book Assistant?"))
        return;

    localStorage.clear();

    window.location.href = "login.html";

}

// ======================================
// Navigation
// ======================================

function openDashboard() {

    window.location.href = "dashboard.html";

}

function goHome() {

    window.location.href = "index.html";

}