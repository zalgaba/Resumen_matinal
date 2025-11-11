import os
import datetime
import requests
from google.oauth2 import service_account
from googleapiclient.discovery import build

# Load environment variables
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# Load Google credentials
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly', 'https://www.googleapis.com/auth/calendar.readonly']
creds = service_account.Credentials.from_service_account_file('google-credentials.json', scopes=SCOPES)

# Gmail API
def get_unread_emails():
    service = build('gmail', 'v1', credentials=creds)
    results = service.users().messages().list(userId='me', labelIds=['INBOX'], q='is:unread').execute()
    messages = results.get('messages', [])
    return len(messages)

# Google Calendar API
def get_today_events():
    service = build('calendar', 'v3', credentials=creds)
    now = datetime.datetime.utcnow().isoformat() + 'Z'
    end_of_day = (datetime.datetime.utcnow().replace(hour=23, minute=59, second=59)).isoformat() + 'Z'
    events_result = service.events().list(calendarId='primary', timeMin=now, timeMax=end_of_day,
                                          singleEvents=True, orderBy='startTime').execute()
    events = events_result.get('items', [])
    return events

# Telegram message sender
def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    requests.post(url, json=payload)

# Compose summary
def compose_summary():
    unread_count = get_unread_emails()
    events = get_today_events()
    today = datetime.datetime.now().strftime("%A %d %B %Y")

    summary = f"📅 *Resumen diario - {today}*\n\n"
    summary += f"📨 Gmail: {unread_count} correos no leídos\n"
    summary += "🗓️ Eventos hoy:\n"
    if events:
        for event in events:
            start = event['start'].get('dateTime', event['start'].get('date'))
            if 'T' in start:
                start_time = datetime.datetime.fromisoformat(start).strftime('%H:%M')
            else:
                start_time = 'Todo el día'
            summary += f"- {start_time} {event.get('summary', 'Sin título')}\n"
    else:
        summary += "- No hay eventos programados\n"

    return summary

# Main execution
if __name__ == "__main__":
    message = compose_summary()
    send_telegram_message(message)
