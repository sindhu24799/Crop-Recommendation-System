document.getElementById('cropForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    const form = e.target;
    const data = {
        nitrogen: form.nitrogen.value,
        phosphorus: form.phosphorus.value,
        potassium: form.potassium.value,
        temperature: form.temperature.value,
        humidity: form.humidity.value,
        ph: form.ph.value,
        rainfall: form.rainfall.value
    };
    const resultDiv = document.getElementById('result');
    resultDiv.textContent = 'Loading...';
    try {
        const response = await fetch('http://localhost:5000/api/recommend', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const result = await response.json();
        if (response.ok) {
            resultDiv.textContent = 'Recommended Crop: ' + result.crop;
        } else {
            resultDiv.textContent = 'Error: ' + (result.message || 'Failed to get recommendation');
        }
    } catch (err) {
        resultDiv.textContent = 'Error: Could not connect to backend.';
    }
});