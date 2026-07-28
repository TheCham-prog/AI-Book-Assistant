console.log("register.js loaded");

const API = "https://ai-book-assistant-production.up.railway.app";

// ======================================
// Register User
// ======================================

async function register() {

    const name = document
        .getElementById("name")
        .value
        .trim();

    const email = document
        .getElementById("email")
        .value
        .trim();

    const password = document
        .getElementById("password")
        .value;

    const confirmPassword = document
        .getElementById("confirmPassword")
        .value;

    // -------------------------------
    // Validation
    // -------------------------------

    if (!name || !email || !password || !confirmPassword) {

        showToast(
            "Please fill all fields.",
            "warning"
        );

        return;

    }

    // Email Validation

    const emailPattern =
        /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (!emailPattern.test(email)) {

        showToast(
            "Enter a valid email address.",
            "warning"
        );

        return;

    }

    // Password Length

    if (password.length < 6) {

        showToast(
            "Password must be at least 6 characters.",
            "warning"
        );

        return;

    }

    // Password Match

    if (password !== confirmPassword) {

        showToast(
            "Passwords do not match.",
            "error"
        );

        return;

    }

    // -------------------------------
    // Register API
    // -------------------------------

    try {

        showSpinner();

        const response = await fetch(

            `${API}/register`,

            {

                method: "POST",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify({

                    name: name,

                    email: email,

                    password: password

                })

            }

        );

        const data = await response.json();

        hideSpinner();

        console.log(data);

        if (!response.ok || !data.success) {

            showToast(

                data.message ||

                "Registration failed.",

                "error"

            );

            return;

        }

        showToast(

            "Registration Successful!",

            "success"

        );

        // Clear Form

        document.getElementById("name").value = "";

        document.getElementById("email").value = "";

        document.getElementById("password").value = "";

        document.getElementById("confirmPassword").value = "";

        // Redirect after 2 seconds

        setTimeout(() => {

            window.location.href = "login.html";

        }, 2000);

    }

    catch (error) {

        hideSpinner();

        console.error(error);

        showToast(

            "Unable to connect to server.",

            "error"

        );

    }

}

// ======================================
// Clear Registration Form
// ======================================

function clearForm() {

    document.getElementById("name").value = "";

    document.getElementById("email").value = "";

    document.getElementById("password").value = "";

    document.getElementById("confirmPassword").value = "";

}

// ======================================
// Enter Key Support
// ======================================

document.addEventListener(

    "DOMContentLoaded",

    () => {

        document.addEventListener(

            "keypress",

            function(event) {

                if (event.key === "Enter") {

                    register();

                }

            }

        );

    }

);