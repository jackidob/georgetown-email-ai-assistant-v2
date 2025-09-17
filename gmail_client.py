import os, base64, email
from typing import List, Dict
from dataclasses import dataclass
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.auth.transport.requests import Request

SCOPES = [
    'https://www.googleapis.com/auth/gmail.readonly',
    'https://www.googleapis.com/auth/gmail.send',
    # To enable labels/sending later, also include:
    # 'https://www.googleapis.com/auth/gmail.modify',
    # 'https://www.googleapis.com/auth/gmail.send',
]

TOKEN_FILE = 'token.json'
CREDS_FILE = 'credentials.json'

@dataclass
class GmailMessage:
    id: str
    threadId: str
    headers: Dict[str, str]
    snippet: str
    body_text: str

def get_service():
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(TOKEN_FILE, 'w') as token:
            token.write(creds.to_json())
    return build('gmail', 'v1', credentials=creds)

def _headers_to_dict(headers_list):
    return {h['name'].lower(): h['value'] for h in headers_list}

def _body_from_parts(parts) -> str:
    if not parts: return ''
    out = []
    for part in parts:
        mime = part.get('mimeType', '')
        body = part.get('body', {})
        data = body.get('data')
        if data:
            try:
                text = base64.urlsafe_b64decode(data.encode('utf-8')).decode('utf-8', errors='ignore')
            except Exception:
                text = ''
            if 'text/plain' in mime:
                out.append(text)
        if part.get('parts'):
            out.append(_body_from_parts(part['parts']))
    return '\n'.join(out)

def fetch_messages(query: str, max_results: int = 50) -> List[GmailMessage]:
    svc = get_service()
    res = svc.users().messages().list(userId='me', q=query, maxResults=max_results).execute()
    ids = [m['id'] for m in res.get('messages', [])]
    out = []
    for mid in ids:
        m = svc.users().messages().get(userId='me', id=mid, format='full').execute()
        payload = m.get('payload', {})
        headers = _headers_to_dict(payload.get('headers', []))
        snippet = m.get('snippet', '')
        body = ''
        if 'parts' in payload:
            body = _body_from_parts(payload['parts'])
        else:
            data = payload.get('body', {}).get('data')
            if data:
                body = base64.urlsafe_b64decode(data.encode('utf-8')).decode('utf-8', errors='ignore')
        out.append(GmailMessage(
            id=m['id'],
            threadId=m['threadId'],
            headers=headers,
            snippet=snippet,
            body_text=body
        ))
    return out
