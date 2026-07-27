const DEFAULT_SETTINGS = {

    theme: "light",

    fontSize: "16px",

    provider: "Auto",

    notifications: true

};

// ==========================================
// Load Settings
// ==========================================

document.addEventListener("DOMContentLoaded", () => {

    loadSettings();

});

// ==========================================
// Load Settings
// ==========================================

function loadSettings() {

    const theme =
        localStorage.getItem("theme") ||
        DEFAULT_SETTINGS.theme;

    const fontSize =
        localStorage.getItem("fontSize") ||
        DEFAULT_SETTINGS.fontSize;

    const provider =
        localStorage.getItem("provider") ||
        DEFAULT_SETTINGS.provider;

    const notifications =
        localStorage.getItem("notifications");

    document.getElementById("theme").value =
        theme;

    document.getElementById("fontSize").value =
        fontSize;

    document.getElementById("provider").value =
        provider;

    document.getElementById("notifications").checked =

        notifications === null
            ? DEFAULT_SETTINGS.notifications
            : notifications === "true";

    applySettings();

}

// ==========================================
// Save Settings
// ==========================================

function saveSettings() {

    showSpinner();

    const theme =
        document.getElementById("theme").value;

    const fontSize =
        document.getElementById("fontSize").value;

    const provider =
        document.getElementById("provider").value;

    const notifications =
        document.getElementById("notifications").checked;

    localStorage.setItem("theme", theme);

    localStorage.setItem("fontSize", fontSize);

    localStorage.setItem("provider", provider);

    localStorage.setItem("notifications", notifications);

    applySettings();

    hideSpinner();

    showToast(
        "Settings saved successfully.",
        "success"
    );

}

// ==========================================
// Apply Settings
// ==========================================

function applySettings() {

    const theme =
        localStorage.getItem("theme") ||
        DEFAULT_SETTINGS.theme;

    const fontSize =
        localStorage.getItem("fontSize") ||
        DEFAULT_SETTINGS.fontSize;

    document.body.classList.remove(

        "light-theme",

        "dark-theme"

    );

    document.body.classList.add(

        theme === "dark"

            ? "dark-theme"

            : "light-theme"

    );

    document.body.style.fontSize =
        fontSize;

}

// ==========================================
// Reset Settings
// ==========================================

function resetSettings() {

    if (!confirm("Reset all settings?")) {

        return;

    }

    showSpinner();

    Object.keys(DEFAULT_SETTINGS).forEach(key => {

        localStorage.removeItem(key);

    });

    hideSpinner();

    loadSettings();

    showToast(
        "Settings reset successfully.",
        "success"
    );

}