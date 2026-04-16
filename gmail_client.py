import os.path
import base64

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Scope defines what access we need → read-only Gmail
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']


def get_gmail_service():
    """
    This function handles authentication with Gmail API.
    It either:
    - loads existing token.json (if already logged in)
    - OR opens browser for login and creates token.json
    """

    creds = None

    # Check if token.json exists (saved login session)
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    # If no valid credentials, perform login
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            # Auto refresh expired token
            creds.refresh(Request())
        else:
            # First-time login → opens browser
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)

        # Save credentials for future runs
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    # Build Gmail service object (used to call Gmail APIs)
    return build('gmail', 'v1', credentials=creds)


def get_latest_emails():
    """
    This function:
    1. Fetches recent emails
    2. Filters only ByteByteGo and pragmatic engineer emails
    3. Extracts email body text
    """

    service = get_gmail_service()

    # Fetch last 10 emails from last 7 days
    # NOTE: we are not filtering ByteByteGo and pragmatic engineer here yet → doing manually below
    results = service.users().messages().list(
        userId='me',
        maxResults=100,
        q="newer_than:7d"
    ).execute()

    messages = results.get('messages', [])

    email_texts = []

    # Loop through each email
    for msg in messages:
        msg_data = service.users().messages().get(
            userId='me', id=msg['id']
        ).execute()

        # Extract email headers (contains sender info)
        headers = msg_data['payload']['headers']

        sender = ""
        for h in headers:
            if h['name'] == 'From':
                sender = h['value']

        # ✅ Filter: only keep ByteByteGo and Pragmatic engineer emails
        if "bytebytego" not in sender.lower() and "pragmaticengineer" not in sender.lower():
            continue

        # Extract email body
        payload = msg_data['payload']
        parts = payload.get('parts', [])

        data = None

        # Emails can have multiple parts (HTML, plain text, etc.)
        if parts:
            for part in parts:
                # We prefer plain text version
                if part['mimeType'] == 'text/plain':
                    data = part['body']['data']
                    break
        else:
            # Fallback if no parts
            data = payload['body']['data']

        # Decode base64 encoded content
        if data:
            text = base64.urlsafe_b64decode(data).decode('utf-8')
            email_texts.append(text)

    return email_texts