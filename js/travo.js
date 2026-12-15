// Progressive enhancements for the original static preview.
// Use the Django app in django_app/ for persistent bookings and messages.
document.addEventListener("DOMContentLoaded", function () {
  var heroButton = document.querySelector(".hero button");
  if (heroButton) {
    heroButton.addEventListener("click", function () {
      window.location.href = "forms.html";
    });
  }

  var searchButton = document.querySelector(".search button");
  var searchInput = document.querySelector(".search input");
  var cards = document.querySelectorAll(".destinations .card");
  if (searchButton && searchInput) {
    searchButton.addEventListener("click", function () {
      var query = searchInput.value.trim().toLowerCase();
      cards.forEach(function (card) {
        card.hidden = query !== "" && !card.textContent.toLowerCase().includes(query);
      });
    });
  }

  var bookingForm = document.querySelector(".booking form");
  if (bookingForm) {
    bookingForm.addEventListener("submit", function (event) {
      event.preventDefault();
      window.alert("This static preview does not save bookings. Run the Django app in django_app to submit a real booking.");
    });
  }

  var newsletterForm = document.querySelector(".newsletter form");
  if (newsletterForm) {
    newsletterForm.addEventListener("submit", function (event) {
      event.preventDefault();
      window.alert("Newsletter subscriptions are not connected yet.");
    });
  }
});
