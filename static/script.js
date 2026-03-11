// Global variables
let currentTab = 'single-number';

// Tab switching functionality
function showTab(tabName) {
    // Hide all tabs
    const tabs = document.querySelectorAll('.tab-content');
    tabs.forEach(tab => {
        tab.classList.remove('active');
    });

    // Remove active class from all buttons
    const buttons = document.querySelectorAll('.tab-btn');
    buttons.forEach(btn => {
        btn.classList.remove('active');
    });

    // Show selected tab and activate button
    document.getElementById(tabName).classList.add('active');
    event.target.classList.add('active');
    
    currentTab = tabName;
}

// Utility functions
function showError(message, containerId) {
    const container = document.getElementById(containerId);
    container.innerHTML = `
        <div class="error-message">
            <strong>Error:</strong> ${message}
        </div>
    `;
}

function showLoading(containerId) {
    const container = document.getElementById(containerId);
    container.innerHTML = `
        <div class="success-message">
            <span class="loading"></span> Processing...
        </div>
    `;
}

function formatJSON(data) {
    return JSON.stringify(data, null, 2);
}

// API Call function
async function callAPI(endpoint, params = {}) {
    try {
        const url = new URL(endpoint, window.location.origin);
        Object.keys(params).forEach(key => {
            if (params[key] !== undefined && params[key] !== null && params[key] !== '') {
                url.searchParams.append(key, params[key]);
            }
        });

        const response = await fetch(url.toString());
        const result = await response.json();
        
        return result;
    } catch (error) {
        throw new Error(`API call failed: ${error.message}`);
    }
}

// Single Number Analysis
async function getSingleNumber() {
    const numberInput = document.getElementById('single-number-input');
    const resultContainer = document.getElementById('single-number-result');
    const number = parseInt(numberInput.value);

    if (isNaN(number)) {
        showError('Please enter a valid number', 'single-number-result');
        return;
    }

    showLoading('single-number-result');

    try {
        const result = await callAPI(`/api/number/${number}`);
        
        if (result.success) {
            const data = result.result;
            const isPrimeClass = data.isPrime ? 'prime-badge' : 'composite-badge';
            const isPrimeText = data.isPrime ? 'Prime' : 'Composite';
            
            resultContainer.innerHTML = `
                <div class="success-message">
                    <h3>Number Analysis Results</h3>
                </div>
                <div class="data-grid">
                    <div class="data-card">
                        <h4>Number</h4>
                        <div class="value">${data.number}</div>
                    </div>
                    <div class="data-card">
                        <h4>Type</h4>
                        <div class="value"><span class="${isPrimeClass}">${isPrimeText}</span></div>
                    </div>
                    <div class="data-card">
                        <h4>Factor Pairs</h4>
                        <div class="value">${data.factorPairs.length}</div>
                    </div>
                    <div class="data-card">
                        <h4>Prime Factors</h4>
                        <div class="value">${Object.keys(data.primeFactorization).length}</div>
                    </div>
                </div>
                
                <div class="list-container">
                    <h4>Factor Pairs:</h4>
                    <ul>
                        ${data.factorPairs.map(pair => `<li>[${pair[0]}, ${pair[1]}]</li>`).join('')}
                    </ul>
                </div>
                
                <div class="list-container">
                    <h4>Prime Factorization:</h4>
                    <ul>
                        ${Object.entries(data.primeFactorization).map(([factor, count]) => 
                            `<li>${factor}<sup>${count}</sup></li>`
                        ).join('')}
                    </ul>
                </div>
            `;
        } else {
            showError(result.error || 'An error occurred', 'single-number-result');
        }
    } catch (error) {
        showError(error.message, 'single-number-result');
    }
}

// Batch Numbers Analysis
async function getBatchNumbers() {
    const input = document.getElementById('batch-numbers-input');
    const resultContainer = document.getElementById('batch-numbers-result');
    const numbersText = input.value.trim();

    if (!numbersText) {
        showError('Please enter numbers separated by commas', 'batch-numbers-result');
        return;
    }

    showLoading('batch-numbers-result');

    try {
        const result = await callAPI('/api/numbers', { numbers: numbersText });
        
        if (result.success) {
            const numbers = result.result.numbers;
            
            resultContainer.innerHTML = `
                <div class="success-message">
                    <h3>Batch Analysis Results</h3>
                    <p>Analyzed ${numbers.length} numbers</p>
                </div>
                <div class="batch-grid">
                    ${numbers.map(num => {
                        const isPrimeClass = num.isPrime ? 'prime-badge' : 'composite-badge';
                        const isPrimeText = num.isPrime ? 'Prime' : 'Composite';
                        
                        return `
                            <div class="single-analysis-card">
                                <div class="success-message">
                                    <h3>Number ${num.number} Analysis</h3>
                                </div>
                                <div class="data-grid">
                                    <div class="data-card">
                                        <h4>Number</h4>
                                        <div class="value">${num.number}</div>
                                    </div>
                                    <div class="data-card">
                                        <h4>Type</h4>
                                        <div class="value"><span class="${isPrimeClass}">${isPrimeText}</span></div>
                                    </div>
                                    <div class="data-card">
                                        <h4>Factor Pairs</h4>
                                        <div class="value">${num.factorPairs.length}</div>
                                    </div>
                                    <div class="data-card">
                                        <h4>Prime Factors</h4>
                                        <div class="value">${Object.keys(num.primeFactorization).length}</div>
                                    </div>
                                </div>
                                
                                <div class="list-container">
                                    <h4>Factor Pairs:</h4>
                                    <ul>
                                        ${num.factorPairs.map(pair => `<li>[${pair[0]}, ${pair[1]}]</li>`).join('')}
                                    </ul>
                                </div>
                                
                                <div class="list-container">
                                    <h4>Prime Factorization:</h4>
                                    <ul>
                                        ${Object.entries(num.primeFactorization).map(([factor, count]) => 
                                            `<li>${factor}<sup>${count}</sup></li>`
                                        ).join('')}
                                    </ul>
                                </div>
                            </div>
                        `;
                    }).join('')}
                </div>
            `;
        } else {
            showError(result.error || 'An error occurred', 'batch-numbers-result');
        }
    } catch (error) {
        showError(error.message, 'batch-numbers-result');
    }
}

// Prime Range
async function getPrimes() {
    const startInput = document.getElementById('prime-start');
    const endInput = document.getElementById('prime-end');
    const resultContainer = document.getElementById('primes-result');
    
    const start = parseInt(startInput.value);
    const end = parseInt(endInput.value);

    if (isNaN(start) || isNaN(end)) {
        showError('Please enter valid start and end numbers', 'primes-result');
        return;
    }

    if (start > end) {
        showError('Start number must be less than or equal to end number', 'primes-result');
        return;
    }

    showLoading('primes-result');

    try {
        const result = await callAPI('/api/primes', { start: start, end: end });
        
        if (result.success) {
            const primes = result.result.primes;
            
            resultContainer.innerHTML = `
                <div class="success-message">
                    <h3>Prime Numbers Found</h3>
                    <p>Range: ${result.result.range.start} to ${result.result.range.end}</p>
                    <p>Total primes found: ${result.result.count}</p>
                </div>
                <div class="list-container">
                    <h4>Prime Numbers:</h4>
                    <ul>
                        ${primes.map(prime => `<li>${prime}</li>`).join('')}
                    </ul>
                </div>
            `;
        } else {
            showError(result.error || 'An error occurred', 'primes-result');
        }
    } catch (error) {
        showError(error.message, 'primes-result');
    }
}

// Factors
async function getFactors() {
    const input = document.getElementById('factors-input');
    const resultContainer = document.getElementById('factors-result');
    const number = parseInt(input.value);

    if (isNaN(number)) {
        showError('Please enter a valid number', 'factors-result');
        return;
    }

    showLoading('factors-result');

    try {
        const result = await callAPI('/api/factors', { number: number });
        
        if (result.success) {
            const factors = result.result.factors;
            
            resultContainer.innerHTML = `
                <div class="success-message">
                    <h3>Factors of ${result.result.number}</h3>
                    <p>Total factors: ${result.result.count}</p>
                </div>
                <div class="list-container">
                    <h4>All Factors:</h4>
                    <ul>
                        ${factors.map(factor => `<li>${factor}</li>`).join('')}
                    </ul>
                </div>
            `;
        } else {
            showError(result.error || 'An error occurred', 'factors-result');
        }
    } catch (error) {
        showError(error.message, 'factors-result');
    }
}

// GCD
async function getGCD() {
    const input = document.getElementById('gcd-input');
    const resultContainer = document.getElementById('gcd-result');
    const numbersText = input.value.trim();

    if (!numbersText) {
        showError('Please enter numbers separated by commas', 'gcd-result');
        return;
    }

    showLoading('gcd-result');

    try {
        const result = await callAPI('/api/gcd', { numbers: numbersText });
        
        if (result.success) {
            const numbers = result.result.numbers;
            const gcd = result.result.gcd;
            
            resultContainer.innerHTML = `
                <div class="success-message">
                    <h3>Greatest Common Divisor</h3>
                    <p>Numbers: ${numbers.join(', ')}</p>
                </div>
                <div class="data-grid">
                    <div class="data-card">
                        <h4>GCD</h4>
                        <div class="value">${gcd}</div>
                    </div>
                </div>
            `;
        } else {
            showError(result.error || 'An error occurred', 'gcd-result');
        }
    } catch (error) {
        showError(error.message, 'gcd-result');
    }
}

// LCM
async function getLCM() {
    const input = document.getElementById('lcm-input');
    const resultContainer = document.getElementById('lcm-result');
    const numbersText = input.value.trim();

    if (!numbersText) {
        showError('Please enter numbers separated by commas', 'lcm-result');
        return;
    }

    showLoading('lcm-result');

    try {
        const result = await callAPI('/api/lcm', { numbers: numbersText });
        
        if (result.success) {
            const numbers = result.result.numbers;
            const lcm = result.result.lcm;
            
            resultContainer.innerHTML = `
                <div class="success-message">
                    <h3>Least Common Multiple</h3>
                    <p>Numbers: ${numbers.join(', ')}</p>
                </div>
                <div class="data-grid">
                    <div class="data-card">
                        <h4>LCM</h4>
                        <div class="value">${lcm}</div>
                    </div>
                </div>
            `;
        } else {
            showError(result.error || 'An error occurred', 'lcm-result');
        }
    } catch (error) {
        showError(error.message, 'lcm-result');
    }
}

// Add event listeners for Enter key
document.addEventListener('DOMContentLoaded', function() {
    // Add Enter key support for all input fields
    const inputs = document.querySelectorAll('input[type="number"], input[type="text"]');
    inputs.forEach(input => {
        input.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                // Find the corresponding button and click it
                const parent = input.closest('.card');
                const button = parent.querySelector('.btn-primary');
                if (button) {
                    button.click();
                }
            }
        });
    });
});