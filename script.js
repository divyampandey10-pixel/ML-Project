const API_URL = 'http://localhost:8000';

const textInput = document.getElementById('textInput');
const detectBtn = document.getElementById('detectBtn');
const resultDiv = document.getElementById('result');
const errorDiv = document.getElementById('error');
const languageName = document.getElementById('languageName');
const languageCode = document.getElementById('languageCode');
const errorMessage = document.getElementById('errorMessage');
const btnText = document.querySelector('.btn-text');
const loader = document.querySelector('.loader');

// Detect language function
async function detectLanguage() {
    const text = textInput.value.trim();
    
    // Hide previous results
    resultDiv.classList.add('hidden');
    errorDiv.classList.add('hidden');
    
    // Validate input
    if (!text) {
        showError('Please enter some text to detect the language.');
        return;
    }
    
    if (text.length < 10) {
        showError('Text is too short for accurate detection. Please provide at least 10 characters or a few words.');
        return;
    }
    
    // Show loading state
    setLoading(true);
    
    try {
        const response = await fetch(`${API_URL}/detect-language`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ text: text })
        });
        
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.detail || 'Failed to detect language');
        }
        
        // Show result
        languageName.textContent = data.language_name;
        languageCode.textContent = data.language_code.toUpperCase();
        
        // Update confidence display
        const confidenceEl = document.getElementById('confidence');
        const probabilityEl = document.getElementById('probability');
        if (confidenceEl && probabilityEl) {
            confidenceEl.textContent = data.confidence.toUpperCase();
            confidenceEl.className = `confidence-badge ${data.confidence}`;
            probabilityEl.textContent = `${(data.probability * 100).toFixed(1)}%`;
        }
        
        resultDiv.classList.remove('hidden');
        
    } catch (error) {
        console.error('Error:', error);
        
        if (error.message.includes('fetch')) {
            showError('Cannot connect to the server. Make sure the backend is running on port 8000.');
        } else {
            showError(error.message || 'An unexpected error occurred. Please try again.');
        }
    } finally {
        setLoading(false);
    }
}

// Show error message
function showError(message) {
    errorMessage.textContent = message;
    errorDiv.classList.remove('hidden');
}

// Set loading state
function setLoading(isLoading) {
    detectBtn.disabled = isLoading;
    if (isLoading) {
        btnText.style.display = 'none';
        loader.style.display = 'block';
    } else {
        btnText.style.display = 'block';
        loader.style.display = 'none';
    }
}

// Event listeners
detectBtn.addEventListener('click', detectLanguage);

textInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter' && e.ctrlKey) {
        detectLanguage();
    }
});

// Example buttons
document.querySelectorAll('.example-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        textInput.value = btn.dataset.text;
        textInput.focus();
        detectLanguage();
    });
});

// Clear error when user starts typing
textInput.addEventListener('input', () => {
    errorDiv.classList.add('hidden');
});
