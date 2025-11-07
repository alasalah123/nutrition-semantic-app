from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
from SPARQLWrapper import SPARQLWrapper, JSON

import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

app = Flask(__name__)

# Configure Gemini AI depuis .env
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')

# Configure SPARQL endpoint
FUSEKI_ENDPOINT = os.getenv('FUSEKI_ENDPOINT', 'http://localhost:3030/ala/query')
sparql = SPARQLWrapper(FUSEKI_ENDPOINT)
sparql.setReturnFormat(JSON)

def create_prompt(user_query):
    return f"""Tu es un expert en SPARQL qui convertit les questions en français en requêtes SPARQL.
Context: Une ontologie de nutrition avec les classes principales:
- Person (propriétés: hasAge, hasBMI, hasHealthCondition, followsDiet, eats)
- Food (sous-classes: Fruit, Vegetable, Meat, DairyProduct)
- Diet (sous-classes: BalancedDiet, LowFatDiet, LowSugarDiet)
- HealthCondition (sous-classes: Diabetes, Obesity, Hypertension)
- Nutrient (instances: VitaminC, Protein)

Question: {user_query}

Génère uniquement la requête SPARQL correspondante, sans explication. La requête doit commencer par:
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX ns: <http://www.semanticweb.org/alaeddine/ontologies/2025/nutrition#>"""

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/query', methods=['POST'])
def query():
    data = request.json
    query_text = data.get('query')
    is_direct_sparql = data.get('is_direct_sparql', False)

    try:
        if not is_direct_sparql:
            # Generate SPARQL query using Gemini AI
            prompt = create_prompt(query_text)
            response = model.generate_content(prompt)
            query_text = response.text.strip()

        # Ensure query has necessary prefixes
        prefixes = """
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX ns: <http://www.semanticweb.org/alaeddine/ontologies/2025/nutrition#>
"""
        # Add prefixes if they're not already in the query
        if not any(prefix in query_text for prefix in ['PREFIX rdf:', 'PREFIX rdfs:', 'PREFIX ns:']):
            query_text = prefixes + query_text

        # Execute SPARQL query
        sparql.setQuery(query_text)
        results = sparql.query().convert()

        return jsonify({
            'success': True,
            'sparql_query': query_text,
            'results': results.get('results', {}).get('bindings', [])
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

if __name__ == '__main__':
    app.run(debug=True)