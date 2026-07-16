// travo.js
// Beginner-friendly JavaScript using var

// --- NAVIGATION ---
var navLinks = document.querySelectorAll("nav a");
for (var i = 0; i < navLinks.length; i++) {
  navLinks[i].addEventListener("click", function() {
    alert("Navigating to: " + this.textContent);
  });
}

// --- HERO BUTTON ---
var heroButton = document.querySelector(".hero button");
heroButton.addEventListener("click", function() {
  alert("Let's start your journey with Travo!");
});

// --- SEARCH FUNCTION ---
var searchBtn = document.querySelector(".search button");
var searchInput = document.querySelector(".search input");

searchBtn.addEventListener("click", function() {
  if (searchInput.value.trim() === "") {
    alert("Please enter a destination to search.");
  } else {
    alert("Searching for: " + searchInput.value);
  }
});

// --- BOOKING FORM ---
var bookingForm = document.querySelector(".booking form");

bookingForm.addEventListener("submit", function(event) {
  event.preventDefault(); // stop page refresh

  var name = bookingForm.querySelector("input[placeholder='Your Name']").value;
  var email = bookingForm.querySelector("input[placeholder='Your Email']").value;
  var destination = bookingForm.querySelector("input[placeholder='Destination']").value;
  var date = bookingForm.querySelector("input[type='date']").value;

  if (!name || !email || !destination || !date) {
    alert("Please fill in all booking details.");
  } else {
    alert("Thank you " + name + "! Your trip to " + destination + " is booked.");
    bookingForm.reset(); // clear form after booking
  }
});

// --- NEWSLETTER ---
var newsletterBtn = document.querySelector(".newsletter button");
var newsletterInput = document.querySelector(".newsletter input");

newsletterBtn.addEventListener("click", function() {
  if (newsletterInput.value.trim() === "") {
    alert("Please enter your email to subscribe.");
  } else {
    alert("Subscribed successfully with: " + newsletterInput.value);
    newsletterInput.value = "";
  }
});
