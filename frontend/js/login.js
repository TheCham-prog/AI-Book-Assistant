console.log("login.js loaded");

const API = "https://ai-book-assistant-production.up.railway.app";

// ======================================
// Login
// ======================================

async function login() {

    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;

    if (!email || !password) {

        showToast("Please enter email and password.", "error");
        return;

    }

    try {

        if (typeof showSpinner === "function") {
            showSpinner();
        }

        const response = await fetch(`${API}/login`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                email,
                password
            })

        });

        const data = await response.json();

        if (typeof hideSpinner === "function") {
            hideSpinner();
        }

        console.log("Login Response:", data);

        if (!response.ok || !data.success) {

            showToast(data.message || "Login failed.", "error");
            return;

        }

        if (!data.user) {

            showToast("User information not received.", "error");
            console.error(data);
            return;

        }

        // ==================================
        // Save User Information
        // ==================================

        localStorage.setItem("user", JSON.stringify(data.user));

        localStorage.setItem("user_id", data.user.id);

        localStorage.setItem("user_name", data.user.name);

        localStorage.setItem("user_email", data.user.email);

        localStorage.setItem("logged_in", "true");

        showToast("Login Successful", "success");

        setTimeout(() => {

            window.location.href = "dashboard.html";

        }, 1000);

    }

    catch (error) {

        if (typeof hideSpinner === "function") {
            hideSpinner();
        }

        console.error(error);

        showToast("Unable to connect to server.", "error");

    }

}

// ======================================
// Logout
// ======================================

function logout() {

    const confirmLogout = confirm("Are you sure you want to logout?");

    if (!confirmLogout) return;

    localStorage.clear();

    showToast("Logged out successfully.", "success");

    setTimeout(() => {

        window.location.href = "login.html";

    }, 700);

}