
// 1. Customer Churn Distribution
const churnCanvas = document.getElementById("churnChart");

if (churnCanvas) {
    new Chart(churnCanvas, {
        type: "doughnut",
        data: {
            labels: ["Active Customers", "Churned Customers"],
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
}

// 2. Contract Type Analysis
const contractCanvas = document.getElementById("contractChart");

if (contractCanvas) {
    new Chart(contractCanvas, {
        type: "bar",
        data: {
            labels: ["Month-to-month", "One year", "Two year"],
            datasets: [{
                label: "Number of Customers",
                data: [3875, 1473, 1695],
                backgroundColor: ["#36A2EB", "#9966FF", "#FFCE56"]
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
}

// 3. Monthly Charges Analysis
const chargesCanvas = document.getElementById("chargesChart");

if (chargesCanvas) {
    new Chart(chargesCanvas, {
        type: "bar",
        data: {
            labels: ["Low Charges", "Medium Charges", "High Charges"],
            datasets: [{
                label: "Illustrative Monthly Charge Values ($)",
                data: [25, 65, 100],
                backgroundColor: ["#4BC0C0", "#FF9F40", "#FF6384"]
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
}
