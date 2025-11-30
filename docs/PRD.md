# 📋 Product Requirements Document (PRD)

## Stash - Personal Knowledge Manager

**Versión:** 1.0  
**Fecha:** 30 de noviembre de 2025  
**Estado:** En desarrollo  
**Autor:** Product Manager

---

## 📌 Tabla de Contenidos

1. [Resumen Ejecutivo](#1-resumen-ejecutivo)
2. [Problema y Oportunidad](#2-problema-y-oportunidad)
3. [Objetivos del Producto](#3-objetivos-del-producto)
4. [Usuarios Objetivo](#4-usuarios-objetivo)
5. [Naming y Branding](#5-naming-y-branding)
6. [Funcionalidades](#6-funcionalidades)
7. [User Stories](#7-user-stories)
8. [Flujos de Usuario](#8-flujos-de-usuario)
9. [Requerimientos No Funcionales](#9-requerimientos-no-funcionales)
10. [Métricas de Éxito](#10-métricas-de-éxito)
11. [Roadmap](#11-roadmap)
12. [Monetización](#12-monetización)

---

## 1. Resumen Ejecutivo

**Stash** es una aplicación de productividad y gestión del conocimiento personal (PKM) diseñada para resolver el problema de la "dispersión de contenido" y la "procrastinación de lectura".

### Propuesta de Valor

> "Captura ahora, consume después. Tu contenido, tu tiempo, tu ritmo."

La aplicación permite a los usuarios guardar cualquier tipo de contenido (videos, podcasts, artículos, papers, recetas, tareas) de forma instantánea, recibir categorización automática mediante IA, y agendar el consumo en su calendario para asegurar que realmente lo consumen.

---

## 2. Problema y Oportunidad

### 2.1 El Problema

| Dolor del Usuario | Descripción |
|-------------------|-------------|
| **Dispersión de contenido** | Enlaces guardados en múltiples lugares: pestañas del navegador, notas, emails, chats |
| **Procrastinación de lectura** | Contenido guardado que nunca se consume |
| **Falta de tiempo** | No hay momento dedicado para consumir contenido guardado |
| **Sobrecarga cognitiva** | Estrés por la cantidad de contenido "pendiente" |
| **Pérdida de contexto** | Olvidar por qué se guardó algo o qué era importante |

### 2.2 La Oportunidad

- **Mercado TAM:** $13.4B (Productividad personal, 2025)
- **Crecimiento:** 12% CAGR
- **Competidores:** Pocket, Instapaper, Readwise (ninguno con agendamiento + IA integrados)
- **Diferenciador:** Única app que combina captura → clasificación IA → agendamiento en calendario

---

## 3. Objetivos del Producto

### 3.1 Objetivos de Negocio

| Objetivo | Métrica | Target Q1 2026 |
|----------|---------|----------------|
| Adquisición | MAU (Monthly Active Users) | 10,000 |
| Activación | Usuarios con 3+ items en semana 1 | 60% |
| Retención | D30 Retention | 25% |
| Revenue | MRR (Monthly Recurring Revenue) | $5,000 |

### 3.2 Objetivos de Producto

1. Reducir el tiempo de captura a menos de 3 segundos
2. Lograr 85%+ de precisión en categorización automática
3. Aumentar tasa de consumo de contenido guardado a 60%+

---

## 4. Usuarios Objetivo

### 4.1 Persona Principal: "El Knowledge Worker"

| Atributo | Descripción |
|----------|-------------|
| **Nombre** | María, 32 años |
| **Ocupación** | Product Manager en startup tech |
| **Comportamiento** | Consume 20+ artículos/semana, 5+ videos, 3+ podcasts |
| **Dolor principal** | Tiene 47 pestañas abiertas y 200+ bookmarks sin organizar |
| **Motivación** | Mantenerse actualizada en su industria sin sentirse abrumada |
| **Dispositivos** | iPhone 15, MacBook Pro, Chrome |

### 4.2 Persona Secundaria: "El Aprendiz Autodidacta"

| Atributo | Descripción |
|----------|-------------|
| **Nombre** | Carlos, 25 años |
| **Ocupación** | Desarrollador Junior aprendiendo por su cuenta |
| **Comportamiento** | Guarda tutoriales de YouTube, papers de ML, cursos online |
| **Dolor principal** | Nunca termina los cursos que empieza |
| **Motivación** | Crecer profesionalmente de forma estructurada |
| **Dispositivos** | Android, Windows, Firefox |

### 4.3 Persona Terciaria: "El Organizador Doméstico"

| Atributo | Descripción |
|----------|-------------|
| **Nombre** | Laura, 40 años |
| **Ocupación** | Manager de operaciones + madre de 2 hijos |
| **Comportamiento** | Guarda recetas, DIY, tareas del hogar |
| **Dolor principal** | Ideas dispersas en WhatsApp, Pinterest, notas |
| **Motivación** | Organizar su vida personal de forma eficiente |
| **Dispositivos** | iPhone, iPad |

---

## 5. Naming y Branding

### 5.1 Opciones de Nombre Evaluadas

| Nombre | Idioma | Puntuación | Justificación |
|--------|--------|------------|---------------|
| **Stash** ⭐ | EN | 9/10 | Evoca "guardar para después". Corto, memorable, dominio disponible. Connotación de tesoro personal. |
| **Luego** | ES | 8/10 | Directo al concepto. Funciona en mercados hispanos. Menos reconocible globalmente. |
| **Queuely** | EN | 7/10 | Combina "queue" con sufijo amigable. Puede ser difícil de pronunciar. |
| **Memora** | ES/EN | 8/10 | Raíz latina universal. Elegante y premium. Puede confundirse con memoria/recordatorios. |
| **Defer** | EN | 7/10 | Minimalista y profesional. Puede sonar negativo ("postergar"). |

### 5.2 Decisión: **Stash**

**Tagline:** "Your content vault"  
**Tagline ES:** "Tu bóveda de contenido"

### 5.3 Identidad Visual (Propuesta)

- **Color primario:** Indigo (#6366F1)
- **Color secundario:** Emerald (#10B981)
- **Color de acento:** Amber (#F59E0B)
- **Tipografía:** Inter (UI) + Space Grotesk (Headings)
- **Estilo:** Minimalista, espacios blancos, bordes redondeados suaves

---

## 6. Funcionalidades

### 6.1 Mapa de Funcionalidades

```text
STASH - FEATURE MAP
├── 📥 INGESTA DE DATOS
│   ├── Share Sheet (iOS/Android)
│   ├── Extensión de navegador (Chrome/Firefox/Safari/Edge)
│   ├── Widget de home screen
│   ├── Copiar/pegar en app
│   ├── Asistente de voz (Siri/Google Assistant)
│   └── Email forwarding (save@stash.app)
│
├── 🤖 CLASIFICACIÓN INTELIGENTE
│   ├── Detección automática de tipo de contenido
│   ├── Categorización por IA (NLP)
│   ├── Extracción de metadatos (título, autor, duración)
│   ├── Generación de resumen automático
│   ├── Sugerencia de tags
│   └── Estimación de tiempo de consumo
│
├── 📅 GESTIÓN Y AGENDAMIENTO
│   ├── Lista de ítems con estados (pendiente/agendado/completado)
│   ├── Priorización (alta/media/baja)
│   ├── Integración Google Calendar
│   ├── Integración Microsoft Outlook
│   ├── Recordatorios push
│   └── Vista de calendario integrada
│
├── 🎧 INTEGRACIONES DE CONSUMO
│   ├── Spotify (podcasts a cola)
│   ├── Deep links a apps nativas
│   ├── Lector interno para artículos
│   └── Reproductor embebido para videos
│
├── 🔍 BÚSQUEDA Y ORGANIZACIÓN
│   ├── Búsqueda por texto
│   ├── Búsqueda semántica (IA)
│   ├── Filtros por categoría/estado/fuente
│   ├── Tags personalizados
│   └── Colecciones/carpetas
│
└── 📊 INSIGHTS Y ANALYTICS
    ├── Estadísticas de consumo
    ├── Tiempo ahorrado
    ├── Categorías más guardadas
    └── Racha de completados
```

### 6.2 Detalle de Funcionalidades Core

#### 6.2.1 Ingesta de Datos

**Share Sheet (iOS/Android)**

| Aspecto | Especificación |
|---------|----------------|
| Trigger | Botón "Compartir" desde cualquier app |
| Datos capturados | URL, título (si disponible), imagen preview |
| Flujo | 1-tap save o expandir para agregar notas |
| Feedback | Confirmación visual + háptico |
| Offline | Encola y sincroniza cuando hay conexión |

**Extensión de Navegador**

| Aspecto | Especificación |
|---------|----------------|
| Browsers | Chrome, Firefox, Safari, Edge |
| Trigger | Click en icono o shortcut (Cmd+Shift+S) |
| UI | Popup con preview + opciones rápidas |
| Datos | URL, título, meta description, selección de texto |
| Autenticación | OAuth con cuenta de Stash |

#### 6.2.2 Categorización Inteligente

**Proceso de Clasificación**

```text
ENTRADA                    PROCESAMIENTO                 SALIDA
┌─────────────┐           ┌──────────────────┐          ┌─────────────────┐
│ URL         │──────────▶│ 1. Scraping      │─────────▶│ Categoría       │
│ Título      │           │    (metadatos)   │          │ (ej: Tecnología)│
│ Descripción │           ├──────────────────┤          ├─────────────────┤
└─────────────┘           │ 2. NLP Analysis  │          │ Tags sugeridos  │
                          │    (GPT-4o-mini) │          │ (ej: [api, node])
                          ├──────────────────┤          ├─────────────────┤
                          │ 3. Classification│          │ Tipo de fuente  │
                          │    (zero-shot)   │          │ (ej: youtube)   │
                          ├──────────────────┤          ├─────────────────┤
                          │ 4. Embedding     │          │ Tiempo estimado │
                          │    (ada-002)     │          │ (ej: 15 min)    │
                          └──────────────────┘          └─────────────────┘
```

**Categorías del Sistema**

| Categoría | Descripción | Icono |
|-----------|-------------|-------|
| Tecnología | Programación, software, gadgets | 💻 |
| Ciencia | Papers, investigación, divulgación | 🔬 |
| Negocios | Startups, finanzas, productividad | 💼 |
| Cocina | Recetas, técnicas culinarias | 🍳 |
| Hogar | DIY, organización, mantenimiento | 🏠 |
| Salud | Fitness, nutrición, bienestar | 🏃 |
| Entretenimiento | Series, películas, música | 🎬 |
| Educación | Cursos, tutoriales, aprendizaje | 📚 |
| Otro | Sin categoría específica | 📌 |

#### 6.2.3 Integraciones de Calendario

**Google Calendar**

| Aspecto | Especificación |
|---------|----------------|
| Auth | OAuth 2.0 (scope: calendar.events) |
| Evento creado | Tipo "reminder" con duración estimada |
| Contenido | Título, URL, resumen IA, deep link |
| Sincronización | Bidireccional (completar en calendar = completar en Stash) |

**Microsoft Outlook**

| Aspecto | Especificación |
|---------|----------------|
| Auth | MSAL (Microsoft Authentication Library) |
| API | Microsoft Graph (/me/calendar/events) |
| Evento creado | Similar a Google Calendar |
| Sincronización | Bidireccional |

#### 6.2.4 Integración Spotify

| Caso de Uso | API Endpoint | Notas |
|-------------|--------------|-------|
| Agregar podcast a cola | POST /me/player/queue | Requiere Spotify Premium |
| Guardar en playlist | POST /playlists/{id}/tracks | Playlist dedicada "Stash Queue" |
| Verificar disponibilidad | GET /search | Buscar episodio por nombre |

**Limitación:** Spotify no permite agregar contenido externo (ej: audio de YouTube). Para esto se sugiere integración con Pocket Casts como alternativa.

---

## 7. User Stories

### 7.1 Epic: Captura de Contenido

| ID | Historia | Prioridad | Sprint |
|----|----------|-----------|--------|
| US-001 | Como usuario, quiero guardar un enlace desde el Share Sheet de mi iPhone para capturarlo en menos de 3 segundos | Alta | 1 |
| US-002 | Como usuario, quiero instalar una extensión en Chrome para guardar páginas con un click | Alta | 2 |
| US-003 | Como usuario, quiero que la app extraiga automáticamente el título y thumbnail para no tener que escribir nada | Alta | 1 |
| US-004 | Como usuario, quiero agregar una nota opcional al guardar para recordar por qué lo guardé | Media | 1 |

### 7.2 Epic: Clasificación Automática

| ID | Historia | Prioridad | Sprint |
|----|----------|-----------|--------|
| US-010 | Como usuario, quiero que la app detecte automáticamente si es video, artículo o podcast para organizar mejor | Alta | 1 |
| US-011 | Como usuario, quiero que la app sugiera una categoría automáticamente para no clasificar manualmente | Alta | 1 |
| US-012 | Como usuario, quiero poder corregir la categoría sugerida para mejorar futuras sugerencias | Media | 2 |
| US-013 | Como usuario, quiero crear mis propias categorías personalizadas para adaptar la app a mi flujo | Media | 3 |

### 7.3 Epic: Agendamiento

| ID | Historia | Prioridad | Sprint |
|----|----------|-----------|--------|
| US-020 | Como usuario, quiero conectar mi Google Calendar para agendar contenido | Alta | 2 |
| US-021 | Como usuario, quiero elegir fecha y hora para consumir un ítem y que aparezca en mi calendario | Alta | 2 |
| US-022 | Como usuario, quiero recibir una notificación 10 minutos antes del momento agendado | Media | 3 |
| US-023 | Como usuario, quiero que al completar un evento en el calendario se marque como leído en Stash | Media | 3 |

### 7.4 Epic: Consumo y Archivo

| ID | Historia | Prioridad | Sprint |
|----|----------|-----------|--------|
| US-030 | Como usuario, quiero marcar un ítem como completado para limpiarlo de mi lista | Alta | 1 |
| US-031 | Como usuario, quiero archivar ítems completados pero poder accederlos después | Alta | 1 |
| US-032 | Como usuario, quiero enviar un podcast a mi cola de Spotify para escucharlo en mi rutina | Media | 3 |
| US-033 | Como usuario, quiero leer artículos directamente en la app con modo de lectura limpio | Baja | 4 |

---

## 8. Flujos de Usuario

### 8.1 Flujo: Captura desde iPhone

```text
┌─────────────────────────────────────────────────────────────────────────┐
│                     FLUJO: GUARDAR DESDE YOUTUBE (iOS)                  │
└─────────────────────────────────────────────────────────────────────────┘

    ┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
    │ YouTube  │────▶│  Share   │────▶│  Stash   │────▶│ Success  │
    │   App    │     │  Sheet   │     │  Action  │     │  Toast   │
    └──────────┘     └──────────┘     └──────────┘     └──────────┘
         │                │                │                │
         │                │                │                │
         ▼                ▼                ▼                ▼
    [Usuario ve      [Tap en         [App extrae      [Confirmación
     video de        botón           URL, título,      háptica +
     interés]        compartir]      thumbnail]        visual]
                          │                │
                          │                ▼
                          │         ┌──────────────┐
                          │         │ ¿Agregar     │
                          │         │ nota? (opt)  │
                          │         └──────────────┘
                          │                │
                          │         [Si] ──┴── [No]
                          │           │          │
                          │           ▼          │
                          │    ┌──────────┐      │
                          │    │ Input    │      │
                          │    │ nota     │      │
                          │    └──────────┘      │
                          │           │          │
                          │           └────┬─────┘
                          │                │
                          │                ▼
                          │         ┌──────────────┐
                          │         │ BACKGROUND:  │
                          │         │ - Guardar DB │
                          │         │ - Clasificar │
                          │         │ - Notificar  │
                          │         └──────────────┘
```

### 8.2 Flujo: Agendar en Calendario

```text
┌─────────────────────────────────────────────────────────────────────────┐
│                     FLUJO: AGENDAR ÍTEM EN GOOGLE CALENDAR              │
└─────────────────────────────────────────────────────────────────────────┘

    ┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐
    │  Lista   │────▶│  Detail  │────▶│ Calendar │────▶│ Confirm  │
    │  Items   │     │   View   │     │  Picker  │     │  Modal   │
    └──────────┘     └──────────┘     └──────────┘     └──────────┘
         │                │                │                │
         ▼                ▼                ▼                ▼
    [Usuario ve      [Tap en         [Selecciona      [Muestra
     lista de        ítem para       fecha/hora]       resumen]
     pendientes]     ver detalle]         │                │
                          │               │                ▼
                          ▼               │         ┌──────────────┐
                    ┌──────────┐         │         │ "Agendado    │
                    │ Botón    │         │         │ para Martes  │
                    │"Agendar" │         │         │ 18:00"       │
                    └──────────┘         │         └──────────────┘
                          │               │                │
                          ▼               │                │
                    ┌──────────────┐     │                │
                    │ ¿Conectado a │     │                │
                    │ Calendar?    │     │                │
                    └──────────────┘     │                │
                          │               │                │
                    [Sí]──┴──[No]        │                │
                     │        │          │                │
                     │        ▼          │                │
                     │  ┌──────────┐     │                │
                     │  │ OAuth    │     │                │
                     │  │ Flow     │     │                │
                     │  └──────────┘     │                │
                     │        │          │                │
                     └────────┼──────────┘                │
                              │                           │
                              ▼                           │
                       ┌─────────────┐                    │
                       │ API CALL:   │                    │
                       │ Crear evento│                    │
                       │ en Google   │───────────────────▶│
                       └─────────────┘
```

---

## 9. Requerimientos No Funcionales

### 9.1 Performance

| Métrica | Objetivo |
|---------|----------|
| Tiempo de carga inicial (app) | < 2 segundos |
| Tiempo de guardado de ítem | < 3 segundos |
| Tiempo de clasificación IA | < 5 segundos |
| Sincronización realtime | < 500ms latencia |

### 9.2 Escalabilidad

| Métrica | Objetivo |
|---------|----------|
| Usuarios concurrentes | 10,000+ |
| Ítems por usuario | Sin límite técnico |
| Requests por segundo | 1,000+ |

### 9.3 Disponibilidad

| Métrica | Objetivo |
|---------|----------|
| Uptime | 99.9% |
| RTO (Recovery Time Objective) | < 1 hora |
| RPO (Recovery Point Objective) | < 5 minutos |

### 9.4 Seguridad

| Aspecto | Implementación |
|---------|----------------|
| Autenticación | OAuth 2.0 (Google, Apple, Microsoft) |
| Autorización | Row Level Security (RLS) en Supabase |
| Encriptación | TLS 1.3 en tránsito, AES-256 en reposo |
| Tokens de integración | Encriptados en BD, refresh automático |

### 9.5 Compatibilidad

| Plataforma | Versión Mínima |
|------------|----------------|
| iOS | 15.0+ |
| Android | 10+ (API 29) |
| Chrome | 100+ |
| Firefox | 100+ |
| Safari | 15+ |
| Edge | 100+ |

---

## 10. Métricas de Éxito

### 10.1 North Star Metric

> **Ítems completados por usuario por semana**

Esta métrica captura el valor central: que los usuarios realmente consuman el contenido que guardan.

### 10.2 Métricas Secundarias

| Categoría | Métrica | Target |
|-----------|---------|--------|
| **Adquisición** | Nuevos usuarios/semana | 500+ |
| **Activación** | % usuarios con 3+ items (D7) | 60% |
| **Engagement** | DAU/MAU ratio | 30%+ |
| **Retención** | D1 / D7 / D30 | 50% / 35% / 25% |
| **Revenue** | Conversión Free→Pro | 5% |
| **Satisfacción** | NPS Score | 50+ |

### 10.3 Métricas de Producto

| Métrica | Descripción | Target |
|---------|-------------|--------|
| Tasa de clasificación correcta | % categorías aceptadas sin corrección | 85%+ |
| Tasa de agendamiento | % ítems que se agendan | 40%+ |
| Tasa de completado | % ítems marcados como completados | 60%+ |
| Tiempo promedio en lista | Días desde guardado hasta completado | < 7 días |

---

## 11. Roadmap

### Fase 1: MVP (Semanas 1-8)

**Objetivo:** Validar el concepto core de captura + clasificación

| Funcionalidad | Semana | Owner |
|--------------|--------|-------|
| Setup proyecto (Supabase, Flutter) | 1 | Backend |
| Modelo de datos + Auth | 1-2 | Backend |
| UI básica lista de ítems | 2-3 | Mobile |
| Captura manual (copiar/pegar) | 3 | Mobile |
| Share Sheet iOS | 4 | Mobile |
| Share Sheet Android | 4 | Mobile |
| Clasificación IA básica | 5-6 | Backend |
| Estados (pendiente/completado) | 6 | Full |
| Testing + Bug fixing | 7-8 | QA |

**Entregable:** App funcional en TestFlight/Play Store Beta

### Fase 2: Integraciones (Semanas 9-14)

**Objetivo:** Agregar valor con integraciones de calendario

| Funcionalidad | Semana | Owner |
|--------------|--------|-------|
| Google Calendar OAuth | 9 | Backend |
| Crear eventos en Calendar | 10 | Backend |
| UI de agendamiento | 10-11 | Mobile |
| Extensión Chrome | 11-12 | Frontend |
| Extensión Safari | 12-13 | Frontend |
| Búsqueda semántica (pgvector) | 13 | Backend |
| Widget iOS | 14 | Mobile |

**Entregable:** Versión 1.0 lista para App Store

### Fase 3: Expansión (Semanas 15-18)

**Objetivo:** Completar el ecosistema de integraciones

| Funcionalidad | Semana | Owner |
|--------------|--------|-------|
| Microsoft Outlook | 15 | Backend |
| Spotify integration | 16 | Backend |
| Web app (Next.js) | 16-17 | Frontend |
| Resúmenes IA avanzados | 17 | Backend |
| Notificaciones inteligentes | 18 | Mobile |

**Entregable:** Versión 1.5 con ecosistema completo

---

## 12. Monetización

### 12.1 Modelo Freemium

| Tier | Precio | Características |
|------|--------|-----------------|
| **Free** | $0 | 50 ítems activos, categorización básica, 1 integración |
| **Pro** | $4.99/mes | Ilimitado, todas las integraciones, búsqueda semántica, analytics |
| **Team** | $9.99/usuario/mes | Todo Pro + espacios compartidos, admin dashboard |

### 12.2 Proyección de Revenue (Año 1)

| Mes | MAU | % Conversión | Pro Users | MRR |
|-----|-----|--------------|-----------|-----|
| M3 | 1,000 | 3% | 30 | $150 |
| M6 | 5,000 | 4% | 200 | $1,000 |
| M9 | 15,000 | 5% | 750 | $3,750 |
| M12 | 30,000 | 5% | 1,500 | $7,500 |

---

## 13. Riesgos y Mitigaciones

| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|--------------|---------|------------|
| Baja adopción de Share Sheet | Media | Alto | Tutoriales onboarding, recordatorios |
| Clasificación IA imprecisa | Media | Alto | Feedback loop, fine-tuning, correcciones |
| Cambios en APIs de terceros | Media | Medio | Abstracciones, múltiples providers |
| Competencia de Pocket/Readwise | Alta | Medio | Diferenciación en agendamiento |
| Costos de IA elevados | Baja | Medio | Caching, modelos más eficientes |

---

## 14. Apéndices

### A. Glosario

| Término | Definición |
|---------|------------|
| PKM | Personal Knowledge Management - Gestión del conocimiento personal |
| Item | Cualquier pieza de contenido guardada (URL, archivo, nota) |
| Share Sheet | Menú de compartir nativo de iOS/Android |
| Zero-shot | Clasificación IA sin entrenamiento específico previo |
| RLS | Row Level Security - Seguridad a nivel de fila en base de datos |

### B. Referencias

- [Apple Share Extension Documentation](https://developer.apple.com/documentation/foundation/nsextensioncontext)
- [Android Share Intent](https://developer.android.com/training/sharing/receive)
- [Chrome Extension Manifest V3](https://developer.chrome.com/docs/extensions/mv3/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [Supabase Documentation](https://supabase.com/docs)

---

*Documento actualizado: 30 de noviembre de 2025*
