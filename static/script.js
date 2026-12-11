// Small client-side helpers for the classroom prototype.
document.querySelectorAll("form").forEach((form) => {
  form.addEventListener("submit", () => {
    const button = form.querySelector('button[type="submit"]');
    if (button && !form.action.includes("/admin/update/")) {
      button.disabled = true;
      button.textContent = "Please wait...";
    }
  });
});
