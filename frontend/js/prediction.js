

const predictionForm = document.getElementById("predictionForm");

predictionForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const formData = new FormData(predictionForm);
    const customer = Object.fromEntries(formData.entries());

    // Convert numeric values
    customer.tenure = Number(customer.tenure);
    customer.MonthlyCharges = Number(customer.MonthlyCharges);
    customer.TotalCharges = Number(customer.TotalCharges);

    const resultBox = document.getElementById("predictionResult");

    resultBox.hidden = false;
    resultBox.innerHTML = "<h3>Predicting customer churn...</h3>";

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(customer)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Prediction failed");
        }

        resultBox.innerHTML = `
            <h3>Prediction Result: ${data.prediction}</h3>
            <p>${data.message}</p>
            <p>
                <strong>Churn Probability:</strong>
                ${data.churn_probability}%
            </p>
        `;

    } catch (error) {
        resultBox.innerHTML = `
            <h3>Prediction Error</h3>
            <p>${error.message}</p>
            <p>Please check whether FastAPI is running.</p>
        `;
        console.error(error);
    }
});
