
document.addEventListener("DOMContentLoaded", function () {

    if (typeof Chart === "undefined") {
        console.error("Chart.js library is not loaded!");
        return;
    }

    // Customer Churn Distribution
    new Chart(document.getElementById("churnChart"), {
        type: "doughnut",
        data: {
            labels: ["Stayed", "Churned"],
            datasets: [{
                data: [5174, 1869],
                backgroundColor: ["#36A2EB", "#FF6384"]
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false
        }
    });

    // Contract Type Analysis
    new Chart(document.getElementById("contractChart"), {
        type: "bar",
        data: {
            labels: ["Month-to-month", "One year", "Two year"],
            datasets: [
                {
                    label: "Stayed",
                    data: [2220, 1307, 1647],
                    backgroundColor: "#36A2EB"
                },
                {
                    label: "Churned",
                    data: [1655, 166, 48],
                    backgroundColor: "#FF6384"
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });

    // Monthly Charges Analysis
    new Chart(document.getElementById("chargesChart"), {
        type: "bar",
        data: {
            labels: ["Stayed", "Churned"],
            datasets: [{
                label: "Average Monthly Charges ($)",
                data: [61.27, 74.44],
                backgroundColor: ["#36A2EB", "#FF6384"]
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });

});