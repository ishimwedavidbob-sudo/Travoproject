// File: js/forms.js

//uko umukiriya azajya akora form wongeyeho na experience ashaka
document.addEventListener("DOMContentLoaded", function () {
  var form = document.querySelector(".booking-form");
  form.addEventListener("submit", function (event) {
    event.preventDefault();
    var destination = form.destination.value;
    var checkin = form.checkin.value;
    var checkout = form.checkout.value;
    var name = form.name.value;
    var email = form.email.value;
    var experienceField = form.querySelector("select[name='experience']");
    var experience = experienceField ? experienceField.value : "";

    // hano ni uguconfirmainga niba umu user akoresheje form yuzuye neza
    if (destination === "" || checkin === "" || checkout === "" || name === "" || email === "") {
      alert("Please fill in all required fields.");
      return;
    }

    // kureba niba check-out yayishyizemo neza
    if (new Date(checkin) >= new Date(checkout)) {
      alert("Check-out date must be after check-in date.");
      return;
    }
    var message = "Booking successful! 🎉\n\n" +
                  "Thank you, " + name + ".\n" +
                  "Destination: " + destination + "\n" +
                  "Check-in: " + checkin + "\n" +
                  "Check-out: " + checkout + "\n" +
                  "Email: " + email + "\n" +
                  "Experience: " + (experience !== "" ? experience : "None selected") + "\n\n" +
                  "We’ll contact you soon with details.";

    alert(message);
    form.reset();
  });
  var inputs = form.querySelectorAll("input, select, textarea");
  inputs.forEach(function (input) {
    input.addEventListener("focus", function () {
      input.style.backgroundColor = "#e6f7ff"; lightblue
    });
    input.addEventListener("blur", function () {
      input.style.backgroundColor = "";
    });
  });
  var addButtons = document.querySelectorAll(".add-experience");
  addButtons.forEach(function (btn) {
    btn.addEventListener("click", function () {
      var chosen = btn.getAttribute("data-experience");
      if (experienceField) {
        experienceField.value = chosen; // auto-select in form
      }
      alert("✅ " + chosen + " has been added to your booking form!");
    });
  });
});
