document.getElementById('comparisonForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const priority = document.getElementById('priority').value;
    const productA = document.getElementById('productA').value;
    const productB = document.getElementById('productB').value;

    if (!priority || !productA || !productB) {
        showError('Please fill in all fields');
        return;
    }

    await compareProducts(priority, productA, productB);
});

async function compareProducts(priority, productA, productB) {
    const loadingDiv = document.getElementById('loading');
    const resultsSection = document.getElementById('results');
    const errorDiv = document.getElementById('error');

    loadingDiv.classList.remove('hidden');
    resultsSection.classList.add('hidden');
    errorDiv.classList.add('hidden');

    try {
        const response = await fetch('/api/compare', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                priority: priority,
                product_a: productA,
                product_b: productB
            })
        });

        const data = await response.json();

        if (!response.ok || data.status === 'error') {
            showError(data.message || 'An error occurred');
            loadingDiv.classList.add('hidden');
            return;
        }

        displayResults(data);

    } catch (error) {
        showError('Network error: ' + error.message);
    } finally {
        loadingDiv.classList.add('hidden');
    }
}

function displayResults(apiResponse) {
    const data = apiResponse.data;
    const tokenUsage = apiResponse.token_usage;

    const resultsSection = document.getElementById('results');
    const errorDiv = document.getElementById('error');

    errorDiv.classList.add('hidden');

    document.getElementById('summary').textContent = data.summary || '';

    const tableBody = document.querySelector('.comparison-table tbody');
    tableBody.innerHTML = '';

    if (data.comparison_table) {
        data.comparison_table.forEach(row => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td><strong>${row.criteria}</strong></td>
                <td>${row.product_a}</td>
                <td>${row.product_b}</td>
            `;
            tableBody.appendChild(tr);
        });
    }

    populateList('proA', data.product_a_pros);
    populateList('conA', data.product_a_cons);
    populateList('proB', data.product_b_pros);
    populateList('conB', data.product_b_cons);

    document.getElementById('priorityAnalysis').textContent = data.priority_analysis || '';
    document.getElementById('finalVerdict').textContent = data.final_verdict || '';

    const score = data.confidence_score || 0;
    const confidenceBar = document.getElementById('confidenceBar');
    const confidenceScore = document.getElementById('confidenceScore');

    setTimeout(() => {
        confidenceBar.style.width = score + '%';
    }, 100);

    confidenceScore.textContent = score + '%';

    
    if (tokenUsage) {
        document.getElementById('promptTokens').textContent =
            tokenUsage.prompt_tokens_estimated || 0;

        document.getElementById('responseTokens').textContent =
            tokenUsage.response_tokens_estimated || 0;

        document.getElementById('totalTokens').textContent =
            tokenUsage.total_tokens_estimated || 0;
    }

    resultsSection.classList.remove('hidden');
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function populateList(elementId, items) {
    const element = document.getElementById(elementId);
    element.innerHTML = '';

    if (items && Array.isArray(items)) {
        items.forEach(item => {
            const li = document.createElement('li');
            li.textContent = item;
            element.appendChild(li);
        });
    }
}

function showError(message) {
    const errorDiv = document.getElementById('error');
    errorDiv.textContent = message;
    errorDiv.classList.remove('hidden');
}

function resetForm() {
    document.getElementById('comparisonForm').reset();
    document.getElementById('results').classList.add('hidden');
    document.getElementById('error').classList.add('hidden');
    window.scrollTo({ top: 0, behavior: 'smooth' });
}