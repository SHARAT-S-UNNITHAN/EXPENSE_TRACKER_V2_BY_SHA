const renderChart = (data, labels) => {
  const canvas = document.getElementById("myChart");
  if (!canvas || typeof Chart === "undefined") return;

  const palette = [
    "rgba(255, 99, 132, 0.2)",
    "rgba(54, 162, 235, 0.2)",
    "rgba(255, 206, 86, 0.2)",
    "rgba(75, 192, 192, 0.2)",
    "rgba(153, 102, 255, 0.2)",
    "rgba(255, 159, 64, 0.2)",
    "rgba(155, 201, 22, 0.2)",
    "rgba(203, 44, 255, 0.2)",
    "rgba(135, 55, 103, 0.2)",
    "rgba(100, 234, 99, 0.2)",
    "rgba(200, 231, 209, 0.2)",
    "rgba(98, 200, 201, 0.2)",
  ];

  new Chart(canvas.getContext("2d"), {
    type: "doughnut",
    data: {
      labels: labels,
      datasets: [
        {
          label: "Last 6 months expenses",
          data: data,
          backgroundColor: palette,
          borderColor: palette.map((color) => color.replace("0.2", "1")),
          borderWidth: 1,
        },
      ],
    },
    options: {
      title: {
        display: true,
        text: "Expenses per category (last 6 months)",
      },
    },
  });
};

const showChartMessage = (message) => {
  const canvas = document.getElementById("myChart");
  if (!canvas) return;
  const note = document.createElement("p");
  note.className = "text-muted mt-3";
  note.textContent = message;
  canvas.insertAdjacentElement("afterend", note);
};

const getChartData = () => {
  fetch("/expense_category_summary")
    .then((res) => {
      if (!res.ok) throw new Error("Could not load summary");
      return res.json();
    })
    .then((results) => {
      const categoryData = results.expense_category_data || {};
      const labels = Object.keys(categoryData);
      const data = Object.values(categoryData);
      if (labels.length === 0) {
        showChartMessage("No expenses in the last 6 months yet.");
        return;
      }
      renderChart(data, labels);
    })
    .catch(() => showChartMessage("Expense summary is unavailable right now."));
};

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", getChartData);
} else {
  getChartData();
}
