// Client-side checks for the original static prototype.
// The Django version in django_app/ performs the actual database save.
document.addEventListener("DOMContentLoaded", function () {
  var form = document.querySelector(".booking-form");
  if (!form) return;

  var experienceField = form.querySelector("select[name='experience']");
  var params = new URLSearchParams(window.location.search);
  var requestedExperience = params.get("experience");
  if (experienceField && requestedExperience) {
    Array.from(experienceField.options).forEach(function (option) {
      if (option.value === requestedExperience) option.selected = true;
    });
  }

  form.addEventListener("submit", function (event) {
    var checkin = form.querySelector("[name='checkin']");
    var checkout = form.querySelector("[name='checkout']");
    if (checkin && checkout && checkin.value && checkout.value <= checkin.value) {
      event.preventDefault();
      checkout.setCustomValidity("Check-out must be after check-in.");
      checkout.reportValidity();
      return;
    }
    if (checkout) checkout.setCustomValidity("");
    // The static HTML preview has no server. Avoid claiming the booking was saved.
    event.preventDefault();
    window.alert("This static preview does not save bookings. Run the Django app in django_app to submit a real booking.");
  });

  document.querySelectorAll(".add-experience").forEach(function (button) {
    button.addEventListener("click", function () {
      var chosen = button.getAttribute("data-experience");
      var bookingUrl = "forms.html?experience=" + encodeURIComponent(chosen);
      window.location.href = bookingUrl;
    });
  });
});
