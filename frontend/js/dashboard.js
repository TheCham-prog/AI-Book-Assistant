const API = "https://ai-book-assistant-production.up.railway.app";

// =====================================
// Page Load
// =====================================

window.onload = async function () {

    checkLogin();

    await loadDashboard();

};

// =====================================
// Check Login
// =====================================

function checkLogin() {

    const userId = localStorage.getItem("user_id");

    if (!userId) {

        showToast("Please login first.","warning");

        window.location.href = "login.html";

    }

}

// =====================================
// Dashboard
// =====================================

async function loadDashboard() {

    await Promise.all([

        loadHistory(),
        loadFavourites(),
        loadReadingProgress()

    ]);

}

// =====================================
// History
// =====================================

async function loadHistory() {

    const container = document.getElementById("history");

    if (!container) return;

    const userId = localStorage.getItem("user_id");

    container.innerHTML = "<p>Loading history...</p>";

    try {

        showSpinner();

        const response = await fetch(

            `${API}/history?user_id=${userId}`

        );

        const data = await response.json();

        hideSpinner();

        if (!response.ok || !data.success) {

            container.innerHTML = "<p>No history available.</p>";

            return;

        }

        if (data.history.length === 0) {

            container.innerHTML = "<p>No history found.</p>";

            return;

        }

        let html = "";

        data.history.forEach(item => {

            html += `

            <div class="history-card">

                <h4>${item.activity}</h4>

                <p>${item.title || ""}</p>

                <small>${item.created_at}</small>

            </div>

            `;

        });

        container.innerHTML = html;

    }

    catch(error){

        console.error(error);

        hideSpinner();

        container.innerHTML =

        "<p>Unable to load history.</p>";

    }

}

// =====================================
// Favourite Books
// =====================================

async function loadFavourites(){

    const container = document.getElementById("favourites");

    if(!container) return;

    const userId = localStorage.getItem("user_id");

    container.innerHTML = "<p>Loading favourites...</p>";

    try{

        showSpinner();

        const response = await fetch(

            `${API}/favourites?user_id=${userId}`

        );

        const data = await response.json();

        hideSpinner();

        if(!response.ok || !data.success){

            container.innerHTML="<p>No favourite books.</p>";

            return;

        }

        if(data.favourites.length===0){

            container.innerHTML="<p>No favourite books.</p>";

            return;

        }

        let html="";

        data.favourites.forEach(book=>{

            html+=`

            <div class="book-card">

                <img

                    src="${book.thumbnail}"

                    onerror="this.src='images/default-book.png'">

                <div>

                    <h4>${book.title}</h4>

                    <p>${book.authors || "Unknown Author"}</p>

                    <button

                        onclick="deleteFavourite(${book.id})">

                        Remove

                    </button>

                </div>

            </div>

            `;

        });

        container.innerHTML=html;

    }

    catch(error){

        console.error(error);

        hideSpinner();

        container.innerHTML="<p>Unable to load favourites.</p>";

    }

}

// =====================================
// Reading Progress
// =====================================

async function loadReadingProgress(){

    const container=document.getElementById("progress");

    if(!container) return;

    const pdfId=localStorage.getItem("uploaded_pdf_id");

    if(!pdfId){

        container.innerHTML="<p>No uploaded PDF.</p>";

        return;

    }

    try{

        showSpinner();

        const response=await fetch(

            `${API}/reading-progress/${pdfId}`

        );

        const data=await response.json();

        hideSpinner();

        if(!response.ok || !data.success){

            container.innerHTML="<p>No reading progress.</p>";

            return;

        }

        const progress=data.progress;

        container.innerHTML=`

            <h3>Reading Progress</h3>

            <p><b>Current Page :</b> ${progress.current_page}</p>

            <p><b>Total Pages :</b> ${progress.total_pages}</p>

            <p><b>${progress.percentage}% Completed</b></p>

            <progress

                value="${progress.percentage}"

                max="100">

            </progress>

        `;

    }

    catch(error){

        console.error(error);

        hideSpinner();

        container.innerHTML="<p>Unable to load progress.</p>";

    }

}

// =====================================
// Clear History
// =====================================

async function clearHistory(){

    if(!confirm("Clear all history?"))

        return;

    const userId=localStorage.getItem("user_id");

    try{

        showSpinner();

        const response=await fetch(

            `${API}/history`,

            {

                method:"DELETE",

                headers:{

                    "Content-Type":"application/json"

                },

                body:JSON.stringify({

                    user_id:userId

                })

            }

        );

        hideSpinner();

        const data=await response.json();

        showToast(data.message,"success");

        loadHistory();

    }

    catch(error){

        console.error(error);

        hideSpinner();

        showToast("Unable to clear history.","error");

    }

}

// =====================================
// Delete Favourite
// =====================================

async function deleteFavourite(id){

    if(!confirm("Remove this favourite?"))

        return;

    try{

        showSpinner();

        const response=await fetch(

            `${API}/favourites/${id}`,

            {

                method:"DELETE"

            }

        );

        const data=await response.json();

        hideSpinner();

        if(data.success){

            showToast("Favourite removed.","success");

            loadFavourites();

        }

        else{

            showToast(data.message,"error");

        }

    }

    catch(error){

        console.error(error);

        hideSpinner();

        showToast("Unable to remove favourite.","error");

    }

}