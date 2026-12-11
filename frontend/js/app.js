
const API_URL = "http://127.0.0.1:5000";

// GET CURRENT USER
function getCurrentUser() {
    try {
        return JSON.parse(
            localStorage.getItem("skillswapCurrentUser") || "null"
        );
    } catch (error) {
        return null;
    }
}

// LOGIN PROTECTION
function protectPage() {
    const protectedPages = [
        "dashboard.html",
        "skills.html",
        "requests.html",
        "profile.html"
    ];

    const currentPage = window.location.pathname
        .split("/")
        .pop()
        .toLowerCase();

    if (protectedPages.includes(currentPage) && !getCurrentUser()) {
        window.location.replace("login.html");
    }
}

protectPage();

// REGISTRATION
const registerForm = document.getElementById("registerForm");

if (registerForm) {
    registerForm.addEventListener("submit", async function(event) {
        event.preventDefault();

        const name = document.getElementById("name").value;
        const email = document.getElementById("email").value;
        const password = document.getElementById("password").value;
        const message = document.getElementById("message");

        message.textContent = "Creating account...";

        try {
            const response = await fetch(`${API_URL}/register`, {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({name, email, password})
            });

            const result = await response.json();
            message.textContent = result.message;

            if (response.ok) {
                registerForm.reset();
            }
        } catch (error) {
            message.textContent =
                "Cannot connect to backend. Please start Flask.";
        }
    });
}

// LOGIN
const loginForm = document.getElementById("loginForm");

if (loginForm) {
    loginForm.addEventListener("submit", async function(event) {
        event.preventDefault();

        const email = document.getElementById("email").value;
        const password = document.getElementById("password").value;
        const message = document.getElementById("message");

        message.textContent = "Logging in...";

        try {
            const response = await fetch(`${API_URL}/login`, {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({email, password})
            });

            const result = await response.json();

            if (response.ok) {
                localStorage.setItem(
                    "skillswapCurrentUser",
                    JSON.stringify(result.user)
                );

                message.textContent = "Login successful!";
                window.location.href = "dashboard.html";
            } else {
                message.textContent = result.message;
            }
        } catch (error) {
            message.textContent = "Cannot connect to backend.";
        }
    });
}

// DASHBOARD
function loadDashboard() {
    const nameElement = document.getElementById("studentName");

    if (!nameElement) return;

    const user = getCurrentUser();

    if (user) {
        nameElement.textContent = "Welcome, " + user.name;
    }
}

loadDashboard();

// LOGOUT
function logout() {
    localStorage.removeItem("skillswapCurrentUser");
    alert("You have logged out successfully!");
    window.location.replace("login.html");
}
