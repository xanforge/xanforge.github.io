document.addEventListener("DOMContentLoaded", () => {
    // Keep the footer year current.
    const year = document.querySelector("footer p");

    if (year) {
        year.textContent =
            `© ${new Date().getFullYear()} Xanforge. All rights reserved.`;
    }

    // Add a subtle visual state while scrolling.
    const navbar = document.querySelector(".navbar");

    if (navbar) {
        window.addEventListener("scroll", () => {
            if (window.scrollY > 20) {
                navbar.classList.add("scrolled");
            } else {
                navbar.classList.remove("scrolled");
            }
        });
    }
});
