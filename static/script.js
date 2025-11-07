async function executeQuery(isDirectSparql) {
    // Reset display elements
    document.getElementById('error').style.display = 'none';
    document.getElementById('generatedQuery').style.display = 'none';
    document.getElementById('resultsTable').style.display = 'none';

    // Get query text from appropriate textarea
    const queryText = isDirectSparql 
        ? document.getElementById('sparqlQuery').value
        : document.getElementById('nlQuery').value;

    if (!queryText.trim()) {
        showError('Veuillez entrer une requête');
        return;
    }

    try {
        const response = await fetch('/query', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                query: queryText,
                is_direct_sparql: isDirectSparql
            })
        });

        const data = await response.json();

        if (!data.success) {
            showError(data.error);
            return;
        }

        // If it's a natural language query, show the generated SPARQL
        if (!isDirectSparql) {
            document.getElementById('generatedQuery').textContent = data.sparql_query;
            document.getElementById('generatedQuery').style.display = 'block';
        }

        displayResults(data.results);
    } catch (error) {
        showError('Erreur lors de l\'exécution de la requête: ' + error.message);
    }
}

function displayResults(results) {
    if (!results || results.length === 0) {
        showError('Aucun résultat trouvé');
        return;
    }

    const table = document.getElementById('resultsTable');
    const header = document.getElementById('tableHeader');
    const body = document.getElementById('tableBody');

    // Clear previous results
    header.innerHTML = '';
    body.innerHTML = '';

    // Create headers
    const variables = Object.keys(results[0]);
    variables.forEach(variable => {
        const th = document.createElement('th');
        th.textContent = variable;
        header.appendChild(th);
    });

    // Create rows
    results.forEach(result => {
        const row = document.createElement('tr');
        variables.forEach(variable => {
            const td = document.createElement('td');
            const value = result[variable].value;
            // If the value is a URI, display only the last part after #
            td.textContent = value.includes('#') ? value.split('#').pop() : value;
            row.appendChild(td);
        });
        body.appendChild(row);
    });

    table.style.display = 'table';
}

function showError(message) {
    const errorDiv = document.getElementById('error');
    errorDiv.textContent = message;
    errorDiv.style.display = 'block';
}