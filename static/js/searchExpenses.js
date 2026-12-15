const searchField = document.querySelector("#searchField");
const tableOutput = document.querySelector(".table-output");
const appTable = document.querySelector(".app-table");
const paginationContainer = document.querySelector(".pagination-container");
const noResults = document.querySelector(".no-results");
const tbody = document.querySelector(".table-body");

const escapeHtml = (value) =>
  String(value ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");

const getCookie = (name) => {
  const value = `; ${document.cookie}`;
  const parts = value.split(`; ${name}=`);
  if (parts.length === 2) return parts.pop().split(";").shift();
  return "";
};

if (searchField && tableOutput && appTable && paginationContainer && noResults && tbody) {
  tableOutput.style.display = "none";

  searchField.addEventListener("keyup", (e) => {
    const searchValue = e.target.value;

    if (searchValue.trim().length > 0) {
      paginationContainer.style.display = "none";
      tbody.innerHTML = "";
      fetch("/search-expenses", {
        body: JSON.stringify({ searchText: searchValue }),
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "X-CSRFToken": getCookie("csrftoken"),
        },
      })
        .then((res) => {
          if (!res.ok) throw new Error("Search request failed");
          return res.json();
        })
        .then((data) => {
          appTable.style.display = "none";
          tableOutput.style.display = "block";

          if (!Array.isArray(data) || data.length === 0) {
            noResults.style.display = "block";
            tableOutput.style.display = "none";
          } else {
            noResults.style.display = "none";
            data.forEach((item) => {
              // Escape every value: descriptions/categories are user supplied.
              tbody.innerHTML += `
                <tr>
                <td>${escapeHtml(item.amount)}</td>
                <td>${escapeHtml(item.category)}</td>
                <td>${escapeHtml(item.description)}</td>
                <td>${escapeHtml(item.date)}</td>
                </tr>`;
            });
          }
        })
        .catch(() => {
          appTable.style.display = "none";
          tableOutput.style.display = "none";
          noResults.style.display = "block";
        });
    } else {
      tableOutput.style.display = "none";
      appTable.style.display = "block";
      paginationContainer.style.display = "block";
      noResults.style.display = "none";
    }
  });
}
