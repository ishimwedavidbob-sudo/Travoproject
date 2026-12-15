// Send the selected home-page experience to the booking preview.
document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll(".add-experience").forEach(function (button) {
    button.addEventListener("click", function () {
      var name = button.getAttribute("data-experience");
      window.location.href = "forms.html?experience=" + encodeURIComponent(name);
    });
  });
});
