document.getElementById('signupForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    const form = e.target;
    const data = {
        name: form.name.value,
        email: form.email.value,
        password: form.password.value
    };
    const resultDiv = document.getElementById('signupResult');
    resultDiv.textContent = 'Signing up...';
    try {
        const response = await fetch('http://localhost:5000/api/signup', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        const result = await response.json();
        if (response.ok) {
            resultDiv.textContent = 'Signup successful! Redirecting to login...';
            setTimeout(() => {
                window.location.href = 'login.html';
            }, 1000);
        } else {
            resultDiv.textContent = result.message || 'Signup failed.';
        }
    } catch (err) {
        resultDiv.textContent = 'Error: Could not connect to backend.';
    }
});