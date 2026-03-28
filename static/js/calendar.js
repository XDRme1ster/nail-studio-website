document.addEventListener('DOMContentLoaded', function () {
  const slotBtns = document.querySelectorAll('.slot-btn');
  const hiddenTime = document.getElementById('selected-time');
  const continueBtn = document.getElementById('continue-btn');

  slotBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      slotBtns.forEach(b => b.classList.remove('selected'));
      btn.classList.add('selected');
      hiddenTime.value = btn.dataset.time;
      if (continueBtn) {
        continueBtn.disabled = false;
        continueBtn.classList.remove('opacity-50');
      }
    });
  });

  // Prevent double submission on booking confirm form
  const bookingForm = document.getElementById('booking-form');
  if (bookingForm) {
    bookingForm.addEventListener('submit', function () {
      const submitBtn = bookingForm.querySelector('[type="submit"]');
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = submitBtn.dataset.loading || 'Wird gesendet…';
      }
    });
  }
});
