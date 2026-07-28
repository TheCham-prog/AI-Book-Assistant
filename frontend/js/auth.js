const API = "https://ai-book-assistant-production.up.railway.app";

// ======================================
// Register
// ======================================

async function register() {

    const name = document.getElementById("name").value.trim();
    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;
    const confirm = document.getElementById("confirmPassword").value;

    if (!name || !email || !password || !confirm) {

        showToast("Please fill all fields.","warning");
        return;

    }

    if (password !== confirm) {

        showToast("Passwords do not match.","warning");
        return;

    }

    try {

        showSpinner();

        const response = await fetch(API + "/register", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                name,
                email,
                password
            })

        });

        const data = await response.json();

        hideSpinner();

        if (data.success) {

            showToast(data.message,"success");

            setTimeout(() => {

                window.location.href = "login.html";

            },1500);

        }

        else {

            showToast(data.message,"error");

        }

    }

    catch(error){

        console.error(error);

        hideSpinner();

        showToast("Unable to connect to server.","error");

    }

}


// ======================================
// Login
// ======================================

async function login() {

    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;

    if (!email || !password) {

        showToast("Please enter email and password.","warning");
        return;

    }

    try {

        showSpinner();

        const response = await fetch(API + "/login", {

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({

                email,
                password

            })

        });

        const data = await response.json();

        hideSpinner();

        if(data.success){

            // Save complete user
            localStorage.setItem("user", JSON.stringify(data.user));

            // Save individual values
            localStorage.setItem("user_id", data.user.id);
            localStorage.setItem("user_name", data.user.name);
            localStorage.setItem("user_email", data.user.email);

            showToast("Login Successful","success");

            setTimeout(()=>{

                window.location.href="dashboard.html";

            },1000);

        }

        else{

            showToast(data.message,"error");

        }

    }

    catch(error){

        console.error(error);

        hideSpinner();

        showToast("Unable to connect to server.","error");

    }

}


// ======================================
// Logout
// ======================================

function logout(){

    if(!confirm("Do you want to logout?")){

        return;

    }

    localStorage.removeItem("user");
    localStorage.removeItem("user_id");
    localStorage.removeItem("user_name");
    localStorage.removeItem("user_email");

    showToast("Logged out successfully.","info");

    setTimeout(()=>{

        window.location.href="login.html";

    },1000);

}