document.addEventListener("DOMContentLoaded", function () {
  const bookingForm = document.querySelector("form");

  if (bookingForm) {
    bookingForm.addEventListener("submit", function (event) {
      const emailField = document.querySelector("input[name='email']");

      const checkInField = document.querySelector("input[name='check_in']");

      const checkOutField = document.querySelector("input[name='check_out']");

      if (emailField) {
        const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        if (!emailPattern.test(emailField.value)) {
          alert("Please enter a valid email address.");
          event.preventDefault();
          return;
        }
      }

      if (checkInField && checkOutField) {
        const checkIn = new Date(checkInField.value);

        const checkOut = new Date(checkOutField.value);

        if (checkOut <= checkIn) {
          alert("Check-out date must be after check-in date.");

          event.preventDefault();
          return;
        }
      }
    });
  }
});
