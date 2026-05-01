document.getElementById('loginForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    const form = e.target;
    const data = {
        email: form.email.value,
        password: form.password.value
    };
    const resultDiv = document.getElementById('loginResult');
    resultDiv.textContent = 'Logging in...';
    try {
        const response = await fetch('http://localhost:5000/api/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const result = await response.json();
        if (response.ok) {
            resultDiv.textContent = 'Login successful! Redirecting...';
            setTimeout(() => {
                window.location.href = 'index.html';
            }, 1000);
        } else {
            resultDiv.textContent = result.message || 'Login failed.';
        }
    } catch (err) {
        resultDiv.textContent = 'Error: Could not connect to backend.';
    }
});