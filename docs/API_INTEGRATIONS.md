# 🔌 Guía de Integraciones API

Este documento detalla cómo conectar Stash con servicios externos de forma gratuita.

---

## 1. Google Calendar (Agendamiento)

Para agendar lecturas en el calendario del usuario.

### Setup en Google Cloud Console
1.  Ir a [Google Cloud Console](https://console.cloud.google.com/).
2.  Crear un nuevo proyecto "Stash App".
3.  Habilitar **Google Calendar API**.
4.  Configurar **OAuth Consent Screen**:
    *   User Type: External (o Test si es personal).
    *   Scopes: `.../auth/calendar.events` (Crear y editar eventos).
5.  Crear Credenciales (OAuth Client ID):
    *   Type: Web Application.
    *   Redirect URI: `http://localhost:8000/auth/google/callback`.

### Flujo de Autenticación
1.  Frontend redirige a URL de Google Auth.
2.  Usuario acepta permisos.
3.  Google redirige al Backend con `code`.
4.  Backend intercambia `code` por `access_token` y `refresh_token`.
5.  Backend guarda tokens encriptados en DB (`user_integrations`).

### Crear Evento (Ejemplo Python)
```python
url = "https://www.googleapis.com/calendar/v3/calendars/primary/events"
event = {
  "summary": f"Leer: {item.title}",
  "description": f"Link: {item.url}\n\n{item.description}",
  "start": {"dateTime": "2025-12-01T10:00:00Z"},
  "end": {"dateTime": "2025-12-01T10:30:00Z"},
}
headers = {"Authorization": f"Bearer {access_token}"}
requests.post(url, json=event, headers=headers)
```

---

## 2. Spotify (Podcasts)

Para enviar episodios de podcast a una playlist o cola.

### Setup en Spotify for Developers
1.  Ir a [Spotify Dashboard](https://developer.spotify.com/dashboard).
2.  Crear App "Stash".
3.  Obtener `Client ID` y `Client Secret`.
4.  Redirect URI: `http://localhost:8000/auth/spotify/callback`.

### Scopes Necesarios
*   `playlist-modify-public`
*   `playlist-modify-private`
*   `user-modify-playback-state` (Solo Premium, para agregar a cola)

### Agregar a Playlist (Ejemplo)
1.  Buscar episodio: `GET /search?q={titulo}&type=episode`
2.  Obtener URI: `spotify:episode:12345`
3.  Agregar: `POST /playlists/{playlist_id}/tracks` body: `{"uris": ["spotify:episode:12345"]}`

---

## 3. Microsoft Outlook (Opcional)

### Setup en Azure Portal
1.  Registrar App en Azure Active Directory.
2.  Permisos (Microsoft Graph): `Calendars.ReadWrite`.
3.  Endpoint: `https://graph.microsoft.com/v1.0/me/events`.

---

## 🔐 Seguridad de Tokens

*   **NUNCA** exponer tokens en el Frontend.
*   Guardar `refresh_token` en base de datos.
*   El `access_token` expira en 1 hora; usar el refresh token para obtener uno nuevo silenciosamente.
