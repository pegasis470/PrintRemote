from pathlib import Path
import os
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ['https://www.googleapis.com/auth/drive.file']


def _get_drive_service(credentials_path: str = 'credentials.json', token_path: str = 'token.json'):
    creds = None
    token_file = Path(token_path)
    if token_file.exists():
        creds = Credentials.from_authorized_user_file(token_path, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not Path(credentials_path).exists():
                raise FileNotFoundError(f"OAuth client credentials not found: {credentials_path}")
            flow = InstalledAppFlow.from_client_secrets_file(credentials_path, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(token_path, 'w') as f:
            f.write(creds.to_json())
    return build('drive', 'v3', credentials=creds)


def upload_pdf_to_drive(file_path: str, folder_id: str = None,
                        credentials_path: str = 'credentials.json', token_path: str = 'token.json'):
    """
    Upload a PDF to Google Drive.

    Returns a dict with at least 'id' (file id) and 'webViewLink' if available.
    """
    p = Path(file_path)
    if not p.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    if p.suffix.lower() != '.pdf':
        raise ValueError("Only PDF files are supported")

    service = _get_drive_service(credentials_path, token_path)

    metadata = {'name': p.name}
    if folder_id:
        metadata['parents'] = [folder_id]

    media = MediaFileUpload(str(p), mimetype='application/pdf', resumable=True)
    created = service.files().create(body=metadata, media_body=media, fields='id,webViewLink').execute()
    return created