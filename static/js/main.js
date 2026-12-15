document.addEventListener("DOMContentLoaded", function () {
  const generateReportButton = document.getElementById("generate-report");
  const exportOptions = document.getElementById("export-options");
  if (generateReportButton && exportOptions) {
    generateReportButton.addEventListener("click", function () {
      exportOptions.classList.remove("hidden");
    });
  }
});
