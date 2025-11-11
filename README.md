# Resumen Diario Automatizado

Este proyecto genera un resumen diario con correos no leídos de Gmail y eventos del día en Google Calendar, y lo envía a un bot de Telegram.

## 🚀 Requisitos

- Cuenta en Google Cloud con APIs de Gmail y Calendar activadas.
- Archivo `google-credentials.json` con credenciales de servicio.
- Bot de Telegram y tu chat ID.
- Railway o Render para desplegar el script.

## 📦 Archivos

- `main.py`: Script principal.
- `requirements.txt`: Dependencias.
- `.env.example`: Variables de entorno.
- `google-credentials.json`: Tus credenciales (no incluidas en este ZIP).

## ⚙️ Instrucciones

1. Clona este repositorio en GitLab.
2. Crea un proyecto en [Railway](https://railway.app).
3. Añade las variables de entorno desde `.env.example`.
4. Sube `google-credentials.json` al entorno.
5. Programa una tarea diaria para ejecutar `python main.py`.

## 📬 Resultado

Cada mañana recibirás un mensaje como este en Telegram:

📅 *Resumen diario - Martes 11 Noviembre*

📨 Gmail: 3 correos no leídos
🗓️ Eventos hoy:
- 10:00 Reunión con María
- 13:00 Médico
