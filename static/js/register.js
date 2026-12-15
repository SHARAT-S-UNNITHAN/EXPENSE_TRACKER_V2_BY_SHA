// Shared by the login and registration pages; every element is optional so the
// script does not throw when a page only renders a subset of the fields.
const usernameField = document.querySelector("#usernameField");
const feedBackArea = document.querySelector(".invalid_feedback");
const emailField = document.querySelector("#emailField");
const emailFeedBackArea = document.querySelector(".emailFeedBackArea");
const usernameSuccessOutput = document.querySelector(".usernameSuccessOutput");
const showPasswordToggle = document.querySelector(".showPasswordToggle");
const passwordField = document.querySelector("#passwordField");
const submitBtn = document.querySelector(".submit-btn");

const getCookie = (name) => {
  const value = `; ${document.cookie}`;
  const parts = value.split(`; ${name}=`);
  if (parts.length === 2) return parts.pop().split(";").shift();
  return "";
};

const csrfHeaders = () => ({
  "Content-Type": "application/json",
  "X-CSRFToken": getCookie("csrftoken"),
});

const setText = (element, message) => {
  if (!element) return;
  element.textContent = message || "";
};

const handleToggleInput = () => {
  if (!showPasswordToggle || !passwordField) return;
  if (showPasswordToggle.textContent === "SHOW") {
    showPasswordToggle.textContent = "HIDE";
    passwordField.setAttribute("type", "text");
  } else {
    showPasswordToggle.textContent = "SHOW";
    passwordField.setAttribute("type", "password");
  }
};

if (showPasswordToggle && passwordField) {
  showPasswordToggle.addEventListener("click", handleToggleInput);
}

if (emailField && emailFeedBackArea) {
  emailField.addEventListener("keyup", (e) => {
    const emailVal = e.target.value;
    emailField.classList.remove("is-invalid");
    emailFeedBackArea.style.display = "none";

    if (emailVal.length > 0) {
      fetch("/authentication/validate-email", {
        body: JSON.stringify({ email: emailVal }),
        method: "POST",
        headers: csrfHeaders(),
      })
        .then((res) => res.json())
        .then((data) => {
          if (data.emailerror) {
            if (submitBtn) submitBtn.disabled = true;
            emailField.classList.add("is-invalid");
            emailFeedBackArea.style.display = "block";
            setText(emailFeedBackArea, data.emailerror);
          } else if (submitBtn) {
            submitBtn.removeAttribute("disabled");
          }
        })
        .catch(() => {
          if (submitBtn) submitBtn.removeAttribute("disabled");
        });
    }
  });
}

if (usernameField && usernameSuccessOutput && feedBackArea) {
  usernameField.addEventListener("keyup", (e) => {
    const usernameVal = e.target.value;
    usernameSuccessOutput.style.display = "block";
    usernameSuccessOutput.textContent = `Checking ${usernameVal}`;
    usernameField.classList.remove("is-invalid");
    feedBackArea.style.display = "none";

    if (usernameVal.length > 0) {
      fetch("/authentication/validate-username", {
        body: JSON.stringify({ username: usernameVal }),
        method: "POST",
        headers: csrfHeaders(),
      })
        .then((res) => res.json())
        .then((data) => {
          usernameSuccessOutput.style.display = "none";
          if (data.usernameerror) {
            usernameField.classList.add("is-invalid");
            feedBackArea.style.display = "block";
            setText(feedBackArea, data.usernameerror);
            if (submitBtn) submitBtn.disabled = true;
          } else if (submitBtn) {
            submitBtn.removeAttribute("disabled");
          }
        })
        .catch(() => {
          usernameSuccessOutput.style.display = "none";
        });
    }
  });
}
