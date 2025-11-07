# 🍎 Application Nutrition - Web Sémantique

Application Flask qui utilise une ontologie OWL, Apache Jena Fuseki et Google Gemini AI pour répondre à des questions sur la nutrition en langage naturel via des requêtes SPARQL.

## 🚀 Fonctionnalités

- ✅ Interface web pour requêtes en langage naturel
- ✅ Exécution directe de requêtes SPARQL
- ✅ Conversion automatique question → SPARQL via Gemini AI
- ✅ Ontologie de nutrition (aliments, régimes, conditions de santé)
- ✅ Recommandations personnalisées

## 📋 Prérequis

- Python 3.8+
- Apache Jena Fuseki 5.6.0+
- Clé API Google Gemini

## 🔧 Installation

### 1. Cloner le repository
```bash
git clone https://github.com/VOTRE_USERNAME/nutrition-semantic-app.git
cd nutrition-semantic-app
```

### 2. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 3. Configurer les variables d'environnement

Créez un fichier `.env` à la racine :
```
GEMINI_API_KEY=votre_clé_api_ici
FUSEKI_ENDPOINT=http://localhost:3030/ala/query
```

### 4. Lancer Fuseki
```bash
cd path/to/apache-jena-fuseki-5.6.0
./fuseki-server.bat  # Windows
./fuseki-server      # Linux/Mac
```

### 5. Créer le dataset dans Fuseki

1. Allez sur http://localhost:3030
2. Créez un dataset nommé "ala" (Persistent TDB2)
3. Uploadez `nutrition_ontology.owl`

### 6. Lancer l'application Flask
```bash
python app.py
```

L'application sera accessible sur http://localhost:5000

## 📂 Structure du projet
```
websem/
│
├── app.py                      # Application Flask principale
├── nutrition_ontology.owl      # Ontologie OWL
├── requirements.txt            # Dépendances Python
├── .env                        # Variables d'environnement (non versionnée)
├── .gitignore                  # Fichiers à ignorer
├── README.md                   # Ce fichier
│
├── templates/
│   └── index.html             # Interface web
│
└── static/
    ├── style.css              # Styles CSS
    └── script.js              # JavaScript
```

## 🧪 Exemples de requêtes

### Langage naturel :
- "Qui a un IMC supérieur à 27 ?"
- "Quel régime est recommandé pour l'obésité ?"
- "Quels aliments contiennent de la vitamine C ?"

### SPARQL direct :
```sparql
SELECT ?person ?age ?bmi
WHERE {
  ?person rdf:type ns:Person .
  ?person ns:hasAge ?age .
  ?person ns:hasBMI ?bmi .
}
```

## 📊 Ontologie

L'ontologie comprend :
- **Classes** : Person, Food, Diet, HealthCondition, Nutrient
- **Propriétés** : hasAge, hasBMI, hasHealthCondition, followsDiet, containsNutrient
- **Instances** : JohnDoe, ala, Apple, ChickenBreast, etc.

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à ouvrir une issue ou une pull request.

## 📝 Licence

MIT License

## 👤 Auteur

ALAEDDINE SALAH - [@votre_github](https://github.com/alasalah123)