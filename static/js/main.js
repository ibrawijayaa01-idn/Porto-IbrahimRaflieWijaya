document.querySelectorAll('a[href="#"]').forEach((link) => {
  link.addEventListener("click", (event) => event.preventDefault());
});

const currentYear = new Date().getFullYear();
document.documentElement.style.setProperty("--current-year", `"${currentYear}"`);
