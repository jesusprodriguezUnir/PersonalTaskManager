# 🏗️ Arquitectura Técnica - Stash (Free Tier Edition)

**Versión:** 1.0  
**Enfoque:** Coste Cero (0€/mes) & Angular + Python  
**Fecha:** 30 de noviembre de 2025

---

## 1. 🧠 Decisión de Backend: Python (FastAPI)

### Recomendación: **Python con FastAPI**

Aunque .NET Core es potente, para este caso de uso específico (Scraping + NLP ligero sin costes), **Python** es el claro ganador.

#### 🏆 Por qué Python gana aquí:
1.  **Ecosistema de Scraping Superior:** Librerías como `BeautifulSoup4` y `requests` son el estándar de la industria. Son más flexibles y requieren menos código "boilerplate" que `HtmlAgilityPack` en C#.
2.  **Procesamiento de Texto (NLP) Gratuito:** Python tiene `spaCy` y `NLTK` que permiten tokenización y análisis de texto localmente de forma muy sencilla. En .NET, `ML.NET` es potente pero tiene una curva de aprendizaje más alta para tareas simples de clasificación de texto.
3.  **Velocidad de Desarrollo:** FastAPI permite crear endpoints asíncronos (crucial para scraping que espera respuesta de red) con validación de tipos automática (Pydantic).

### Stack Backend Propuesto:
- **Framework:** FastAPI (Rápido, asíncrono, auto-documentado).
- **Scraping:** `BeautifulSoup4` + `httpx` (Cliente HTTP asíncrono).
- **NLP/Categorización:** `scikit-learn` (para clasificación simple) o lógica pura de Python con diccionarios de keywords.
- **Task Queue (Opcional):** `APScheduler` (para tareas en background sin necesidad de Redis/Celery complejo).

---

## 2. 🤖 Estrategia de "IA" Gratuita y Categorización

Para cumplir la restricción de **coste cero**, no usaremos LLMs (GPT/Claude). Usaremos técnicas clásicas de Recuperación de Información.

### 2.1 Extracción de Metadatos (Scraping)
El sistema extraerá automáticamente los **Open Graph Tags** (`<meta property="og:title">`, etc.) que usan Facebook/Twitter/LinkedIn para las previsualizaciones.

**Lógica de Extracción:**
1.  Hacer GET a la URL.
2.  Parsear HTML.
3.  Buscar tags prioritarios: `og:title` > `<title>`, `og:description` > `<meta name="description">`, `og:image`.

### 2.2 Categorización "Offline" (Keyword Matching)
Implementaremos un **Clasificador Basado en Reglas (Rule-Based Classifier)**. Es determinista, gratis y muy rápido.

**Algoritmo:**
1.  **Normalización:** Convertir texto (Título + Descripción) a minúsculas, eliminar acentos y stop-words (el, la, los...).
2.  **Diccionario de Tópicos:**
    ```python
    TAXONOMY = {
        "Tecnología": ["python", "code", "programación", "angular", "api", "software", "linux"],
        "Cocina": ["receta", "ingredientes", "horno", "cocinar", "salsa", "chef"],
        "Ciencia": ["estudio", "paper", "investigación", "nasa", "física", "biología"],
        "Productividad": ["notion", "tiempo", "hábito", "organización", "agenda"]
    }
    ```
3.  **Scoring:** Contar ocurrencias de palabras clave en el texto extraído. La categoría con más "hits" gana.
4.  **Fallback:** Si no hay coincidencias, asignar "General" o "Sin Categoría".

---

## 3. 💾 Selección de Base de Datos: PostgreSQL (Supabase)

### Recomendación: **PostgreSQL (vía Supabase Free Tier)**

#### 🆚 Comparativa Rápida
*   **MongoDB Atlas (Free):** Bueno para JSON, pero el límite de 512MB es estricto y las relaciones (Items <-> Categorías) se vuelven complejas de mantener en código.
*   **Supabase (PostgreSQL):** 500MB de base de datos (suficiente para miles de enlaces de texto), Auth incluido gratis, API instantánea y soporte para **JSONB**.

#### 🏆 Por qué Supabase:
1.  **Relacional + JSON:** Puedes guardar los metadatos del scraping (que pueden variar) en una columna `JSONB` mientras mantienes la estructura rígida para `id`, `created_at`, `user_id`.
2.  **Auth Integrado:** Te ahorras construir un sistema de login. Supabase Auth maneja usuarios gratis.
3.  **Row Level Security (RLS):** Seguridad robusta desde la base de datos.

---

## 4. 📐 Diseño del Modelo de Datos (Schema)

### Diagrama Entidad-Relación Simplificado

```sql
-- Tabla principal de ítems
CREATE TABLE items (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL, -- Link a auth.users
    
    -- Datos Core
    url TEXT NOT NULL,
    title TEXT,
    description TEXT,
    image_url TEXT,
    
    -- Clasificación
    category_id UUID REFERENCES categories(id),
    auto_tags TEXT[], -- Array de strings para tags detectados
    
    -- Estado
    status TEXT DEFAULT 'inbox' CHECK (status IN ('inbox', 'reading', 'completed', 'archived')),
    is_favorite BOOLEAN DEFAULT false,
    
    -- Integraciones
    calendar_event_id TEXT, -- ID externo de Google Calendar
    
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Categorías (Predefinidas + Usuario)
CREATE TABLE categories (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID, -- NULL para categorías globales del sistema
    name TEXT NOT NULL,
    keywords TEXT[], -- Palabras clave para el auto-tagging (Ej: ['receta', 'cocina'])
    color TEXT,
    
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Integraciones (Tokens)
-- Nota: Supabase maneja Auth, pero tokens de terceros (Spotify) se guardan aquí encriptados
CREATE TABLE user_integrations (
    user_id UUID PRIMARY KEY,
    spotify_refresh_token TEXT,
    google_calendar_refresh_token TEXT,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);
```

---

## 5. 🗺️ Roadmap de Implementación (MVP)

### Fase 1: Core Backend (Python) & DB
1.  Configurar proyecto **FastAPI**.
2.  Crear endpoint `POST /items/preview`: Recibe URL, ejecuta scraping (`BeautifulSoup`), devuelve JSON con título/img.
3.  Implementar lógica de **Categorización** (función pura Python).
4.  Configurar **Supabase** y aplicar esquema SQL.

### Fase 2: Frontend Angular
1.  Setup **Angular 17+** (Standalone Components).
2.  Crear servicio `ItemService` para comunicar con FastAPI.
3.  Componente `LinkInput`: Input para pegar URL + vista previa de tarjeta.
4.  Componente `Dashboard`: Grid de tarjetas con filtros por categoría.

### Fase 3: Integraciones & Refinamiento
1.  Conectar **Google Calendar API** (desde Frontend o Backend proxy).
2.  Implementar "Agendar Lectura": Botón que abre modal de fecha y envía a Calendar.
3.  Despliegue:
    *   **Frontend:** Vercel o Netlify (Gratis).
    *   **Backend:** Render.com (Free Tier) o Railway (Trial/Low cost).
    *   **DB:** Supabase (Free Tier).

---

## 6. 💻 Ejemplo de Código: Servicio de Scraping (Python)

```python
import httpx
from bs4 import BeautifulSoup

async def scrape_metadata(url: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Estrategia de extracción segura
        title = soup.find("meta", property="og:title")
        title = title["content"] if title else soup.title.string
        
        desc = soup.find("meta", property="og:description")
        description = desc["content"] if desc else ""
        
        image = soup.find("meta", property="og:image")
        image_url = image["content"] if image else None
        
        return {
            "title": title,
            "description": description,
            "image_url": image_url,
            "original_url": url
        }

def categorize_text(text: str, taxonomy: dict) -> str:
    text = text.lower()
    scores = {cat: 0 for cat in taxonomy}
    
    for cat, keywords in taxonomy.items():
        for word in keywords:
            if word in text:
                scores[cat] += 1
    
    # Obtener categoría con más coincidencias
    best_match = max(scores, key=scores.get)
    return best_match if scores[best_match] > 0 else "General"
```
