// experience.js
// Beginner-friendly code using var

// Select all "Add to Booking" buttons
var buttons = document.querySelectorAll(".add-experience");

// Loop through each button and add click event
for (var i = 0; i < buttons.length; i++) {
  buttons[i].addEventListener("click", function() {
    var experienceName = this.getAttribute("data-experience");
    alert("✅ " + experienceName + " has been added to your booking!");
  });
}
