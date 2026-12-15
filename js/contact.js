// The browser-only contact page is a visual prototype; Django stores messages.
document.addEventListener("DOMContentLoaded", function () {
  var form = document.querySelector("form");
  if (!form) return;
  form.addEventListener("submit", function (event) {
    event.preventDefault();
    window.alert("This static preview does not save messages. Run the Django app in django_app to contact Travo.");
  });
});
