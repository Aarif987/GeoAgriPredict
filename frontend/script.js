document.addEventListener('DOMContentLoaded', () => {
    let currentStep = 1;
    
    const stepContents = document.querySelectorAll('.step-content');
    const stepCircles = document.querySelectorAll('.step-circle');
    const stepLines = document.querySelectorAll('.step-line');
    
    const nextToStep2Btn = document.getElementById('next-to-step-2');
    const backToStep1Btn = document.getElementById('back-to-step-1');
    const submitBtn = document.getElementById('submit-button');
    const adjustInputsBtn = document.getElementById('adjust-inputs-button');
    const newAnalysisBtn = document.getElementById('new-analysis-button');
    const resultsContainer = document.getElementById('results-container');

    const populateWithSampleData = () => {
        document.getElementById('soilPh').value = '6.5';
        document.getElementById('nitrogen').value = '90';
        document.getElementById('phosphorus').value = '42';
        document.getElementById('potassium').value = '43';
        document.getElementById('rainfall').value = '87';
        document.getElementById('temperature').value = '20.8';
        document.getElementById('location').value = 'Punjab';
        document.getElementById('season').value = 'Rabi';
        document.getElementById('humidity').value = '82';
        document.getElementById('area').value = '5';
        document.getElementById('fertilizer').value = '70000';
        document.getElementById('pesticide').value = '2';
    };

    const showStep = (stepNumber) => {
        currentStep = stepNumber;
        stepContents.forEach(step => step.classList.add('hidden'));
        document.getElementById(`step-${stepNumber}`).classList.remove('hidden');
        updateStepper();
    };

    const updateStepper = () => {
        stepCircles.forEach((circle, index) => {
            if (index < currentStep) {
                circle.classList.add('active');
            } else {
                circle.classList.remove('active');
            }
        });
        stepLines.forEach((line, index) => {
            if (index < currentStep - 1) {
                line.classList.add('active');
            } else {
                line.classList.remove('active');
            }
        });
    };

    const validateStep1 = () => {
        const requiredFields = ['soilPh', 'nitrogen', 'phosphorus', 'potassium', 'rainfall', 'temperature'];
        for (const fieldId of requiredFields) {
            const field = document.getElementById(fieldId);
            if (!field.value || field.value.trim() === '') {
                console.error(`Validation failed: Please fill out the '${field.previousElementSibling.innerText}' field in Step 1.`);
                return false;
            }
        }
        return true;
    };

    const validateStep2 = () => {
        const requiredFields = ['location', 'season', 'humidity', 'area', 'fertilizer', 'pesticide'];
        for (const fieldId of requiredFields) {
            const field = document.getElementById(fieldId);
            if (!field.value || field.value.trim() === '') {
                console.error(`Validation failed: Please fill out the '${field.previousElementSibling.innerText}' field in Step 2.`);
                return false;
            }
        }
        return true;
    };

    const collectFormData = () => {
        return {
            N: parseFloat(document.getElementById('nitrogen').value),
            P: parseFloat(document.getElementById('phosphorus').value),
            K: parseFloat(document.getElementById('potassium').value),
            temperature: parseFloat(document.getElementById('temperature').value),
            humidity: parseFloat(document.getElementById('humidity').value),
            Ph: parseFloat(document.getElementById('soilPh').value),
            rainfall: parseFloat(document.getElementById('rainfall').value),
            area: parseFloat(document.getElementById('area').value),
            fertilizer: parseFloat(document.getElementById('fertilizer').value),
            pesticide: parseFloat(document.getElementById('pesticide').value),
            season: document.getElementById('season').value,
        };
    };
    
    const handleSubmit = async () => {
        if (!validateStep1() || !validateStep2()) {
            alert('Please make sure all fields are filled out before submitting.');
            return;
        }

        const buttonText = submitBtn.querySelector('.button-text');
        const loader = submitBtn.querySelector('.loader');

        buttonText.classList.add('hidden');
        loader.classList.remove('hidden');
        submitBtn.disabled = true;

        try {
            const formData = collectFormData();
            
            const response = await fetch('http://127.0.0.1:8000/api/recommend', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData)
            });

            const responseText = await response.text();

            if (!responseText) {
                throw new Error('The server returned an empty response.');
            }

            let data;
            try {
                data = JSON.parse(responseText);
            } catch (e) {
                console.error('The server response was not valid JSON:', responseText);
                throw new Error('The server sent a response that could not be understood.');
            }
            
            if (response.ok) {
                renderResults(data);
                showStep(3);
            } else {
                const errorInfo = data.error?.detail || data.error || 'Failed to get recommendations';
                throw new Error(JSON.stringify(errorInfo));
            }
        } catch (error) {
            console.error('Error:', error);
            alert(`Failed to get crop recommendations: ${error.message}`);
        } finally {
            buttonText.classList.remove('hidden');
            loader.classList.add('hidden');
            submitBtn.disabled = false;
        }
    };

        const renderResults = (recommendation) => {
        resultsContainer.innerHTML = ''; // Clear previous results

        if (!recommendation || !recommendation.recommended_crop) {
            resultsContainer.innerHTML = `<div class="card"><div class="card-content" style="text-align:center;"><p>No valid recommendation received. Please check inputs.</p></div></div>`;
            return;
        }

    // Create ONLY the result card directly
    const resultCard = document.createElement('div');
        resultCard.className = 'card result-card'; // Add both classes here
        resultCard.innerHTML = `
            <div class="card-header">
                <h2>Crop Recommendation</h2>
                <p>Based on your input:</p>
                <h3>${recommendation.recommended_crop}</h3>
            </div>
            <div class="card-content">
                <div class="result-item">
                    <span>Predicted Yield:</span>
                    <span>${recommendation.predicted_yield.toFixed(2)} tons/hectare</span>
                </div>
            </div>
        `;
        resultsContainer.appendChild(resultCard);
    };

    const clearForm = () => {
        const inputs = document.querySelectorAll('input, select');
        inputs.forEach(input => { input.value = ''; });
    };

    nextToStep2Btn.addEventListener('click', () => {
        if (validateStep1()) {
            showStep(2);
        }
    });
    
    backToStep1Btn.addEventListener('click', () => showStep(1));
    submitBtn.addEventListener('click', handleSubmit);
    adjustInputsBtn.addEventListener('click', () => showStep(2));
    newAnalysisBtn.addEventListener('click', () => {
        clearForm();
        showStep(1);
    });

    showStep(1);
    populateWithSampleData();
});