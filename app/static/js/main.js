// Auto-dismiss flash messages after 3 seconds
document.addEventListener("DOMContentLoaded", () => {
    setTimeout(() => {
        document.querySelectorAll(".alert-dismissible").forEach((el) => {
            el.classList.remove("show");
        });
    }, 3000);
});