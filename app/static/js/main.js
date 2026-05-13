const bookingForm = document.querySelector("#booking-form");
const menuToggle = document.querySelector(".menu-toggle");
const siteNav = document.querySelector("#site-nav");

if (menuToggle && siteNav) {
  menuToggle.addEventListener("click", () => {
    const isOpen = menuToggle.getAttribute("aria-expanded") === "true";
    menuToggle.setAttribute("aria-expanded", String(!isOpen));
    siteNav.classList.toggle("is-open", !isOpen);
  });

  siteNav.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      menuToggle.setAttribute("aria-expanded", "false");
      siteNav.classList.remove("is-open");
    });
  });
}

function setBookingFeedback(message, type) {
  const feedback = document.querySelector("#booking-feedback");
  if (!feedback) {
    return;
  }

  feedback.textContent = message;
  feedback.hidden = false;
  feedback.classList.remove("form-message-success", "form-message-error");
  feedback.classList.add(type === "success" ? "form-message-success" : "form-message-error");
  feedback.setAttribute("role", type === "success" ? "status" : "alert");
}

function clearBookingErrors() {
  document.querySelectorAll("[data-error-for]").forEach((errorElement) => {
    errorElement.textContent = "";
  });
}

function showBookingErrors(errors) {
  Object.entries(errors).forEach(([fieldName, message]) => {
    const errorElement = document.querySelector(`[data-error-for="${fieldName}"]`);
    if (errorElement) {
      errorElement.textContent = message;
    }
  });
}

if (bookingForm && window.fetch) {
  bookingForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const submitButton = bookingForm.querySelector('button[type="submit"]');
    const originalButtonText = submitButton ? submitButton.textContent : "";

    clearBookingErrors();
    if (submitButton) {
      submitButton.disabled = true;
      submitButton.textContent = "Отправляем...";
    }

    try {
      const response = await fetch(bookingForm.action, {
        method: "POST",
        body: new FormData(bookingForm),
        headers: {
          "Accept": "application/json",
          "X-Requested-With": "fetch",
        },
      });

      if (!response.ok) {
        setBookingFeedback("Не удалось отправить заявку. Попробуйте еще раз чуть позже.", "error");
        return;
      }

      const result = await response.json();
      if (result.ok) {
        setBookingFeedback(result.message, "success");
        bookingForm.reset();
        return;
      }

      showBookingErrors(result.errors || {});
      setBookingFeedback(result.message || "Проверьте поля формы.", "error");
    } catch (error) {
      setBookingFeedback("Не удалось отправить заявку. Проверьте подключение и попробуйте еще раз.", "error");
    } finally {
      if (submitButton) {
        submitButton.disabled = false;
        submitButton.textContent = originalButtonText;
      }
    }
  });
}
