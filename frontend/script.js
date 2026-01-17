const form = document.getElementById('uploadForm');

form.addEventListener('submit', async (e) => {
    e.preventDefault();

    const xrayFile = document.getElementById('xray').files[0];
    const ctFile = document.getElementById('ct').files[0];

    const formData = new FormData();
    formData.append('xray', xrayFile);
    formData.append('ct', ctFile);

    const response = await fetch('http://127.0.0.1:8000/predict', {
        method: 'POST',
        body: formData
    });

    const result = await response.json();

    document.getElementById('result').innerHTML = `
        <h2>Prediction: ${result.prediction}</h2>
        <p>Confidence: ${result.confidence}</p>
    `;
});
