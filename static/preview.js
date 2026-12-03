"use strict";

const previewFields = [
  ["full_name", "preview-name", "Your full name"],
  ["post", "preview-post", "Your post"],
  ["year_joined", "preview-year", "Year"],
];

let currentPhotoUrl = "";

/**
 * Copy the applicant's current form values into the card preview.
 */
function updateCardText() {
  previewFields.forEach(function (field) {
    const input = document.getElementById(field[0]);
    const preview = document.getElementById(field[1]);
    preview.textContent = input.value.trim() || field[2];
  });

  const parishSelect = document.getElementById("parish_code");
  const selectedParish = parishSelect.options[parishSelect.selectedIndex];
  const parishName = selectedParish.dataset.short || "Your parish";
  document.getElementById("preview-parish").textContent = parishName;
}

/**
 * Show a selected JPG or PNG photo in the card preview on this device.
 */
function updateCardPhoto() {
  const photoInput = document.getElementById("photo");
  const photoImage = document.getElementById("card-photo");
  const photoPlaceholder = document.getElementById("photo-placeholder");
  const photo = photoInput.files[0];

  if (currentPhotoUrl) {
    URL.revokeObjectURL(currentPhotoUrl);
    currentPhotoUrl = "";
  }

  if (!photo) {
    photoImage.hidden = true;
    photoImage.removeAttribute("src");
    photoPlaceholder.hidden = false;
    return;
  }

  if (photo.type !== "image/jpeg" && photo.type !== "image/png") {
    photoInput.value = "";
    photoImage.hidden = true;
    photoPlaceholder.hidden = false;
    window.alert("Please choose a JPG or PNG photo.");
    return;
  }

  currentPhotoUrl = URL.createObjectURL(photo);
  photoImage.src = currentPhotoUrl;
  photoImage.hidden = false;
  photoPlaceholder.hidden = true;
}

/**
 * Connect the form fields to their live card preview.
 */
function connectCardPreview() {
  document.querySelectorAll("#full_name, #post, #year_joined, #parish_code")
    .forEach(function (input) {
      input.addEventListener("input", updateCardText);
      input.addEventListener("change", updateCardText);
    });

  document.getElementById("photo").addEventListener("change", updateCardPhoto);
  updateCardText();
}

document.addEventListener("DOMContentLoaded", connectCardPreview);
