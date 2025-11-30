from typing import List, Dict

# Simple taxonomy for keyword matching
TAXONOMY = {
    "Tecnología": [
        "python", "javascript", "code", "programación", "software", "api", "linux", 
        "angular", "react", "vue", "node", "aws", "cloud", "docker", "kubernetes",
        "ai", "machine learning", "data", "tech", "developer", "git"
    ],
    "Cocina": [
        "receta", "cocina", "ingredientes", "horno", "salsa", "comida", "chef",
        "postre", "cena", "almuerzo", "desayuno", "vegano", "vegetariano", "carne",
        "pollo", "pescado", "pasta", "arroz"
    ],
    "Ciencia": [
        "ciencia", "investigación", "estudio", "paper", "nasa", "biología", "física",
        "química", "astronomía", "espacio", "científico", "teoría", "descubrimiento"
    ],
    "Negocios": [
        "startup", "negocio", "dinero", "finanzas", "marketing", "ventas", "economía",
        "inversión", "bolsa", "mercado", "empresa", "liderazgo", "gestión", "productividad"
    ],
    "Salud": [
        "salud", "ejercicio", "dieta", "medicina", "bienestar", "fitness", "yoga",
        "mental", "psicología", "médico", "hospital", "enfermedad", "tratamiento"
    ],
    "Entretenimiento": [
        "película", "serie", "cine", "música", "juego", "videojuego", "netflix",
        "hbo", "spotify", "youtube", "stream", "gamer", "consola", "arte"
    ]
}

def categorize_content(title: str, description: str) -> Dict[str, any]:
    """
    Categorizes content based on keyword matching in title and description.
    Returns the best matching category and a list of detected tags.
    """
    text = f"{title} {description}".lower()
    
    scores = {cat: 0 for cat in TAXONOMY}
    detected_tags = []
    
    for cat, keywords in TAXONOMY.items():
        for word in keywords:
            if word in text:
                scores[cat] += 1
                if word not in detected_tags:
                    detected_tags.append(word)
    
    # Find category with max score
    best_category = max(scores, key=scores.get)
    
    # If no keywords matched, return "Otros"
    if scores[best_category] == 0:
        best_category = "Otros"
        
    return {
        "category": best_category,
        "tags": detected_tags,
        "confidence": scores[best_category]
    }
