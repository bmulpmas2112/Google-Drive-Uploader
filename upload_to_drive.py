import os
import pickle
import google.auth
import googleapiclient.http
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

file_path = 'G:\Money\Money I am owed\Main\Money Spreadsheet.xlsx'
folder_id = '1m4DpqRI7ekF9baiac_wH2GQDUGDyq2ww'

SCOPES = ['https://www.googleapis.com/auth/drive.file']

creds = None
if os.path.exists('token.pickle'):
    with open ('token.pickle', 'rb') as token:
        creds = pickle.load(token)

if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
    else:
        flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
        creds = flow.run_local_server(port=0)

    with open('token.pickle', 'wb') as token:
        pickle.dump(creds, token)

drive_service = build('drive', 'v3', credentials=creds)

file_metadata = {
    'name': os.path.basename(file_path),
    'parent': [folder_id]
}
media = googleapiclient.http.MediaFileUpload(file_path, resumable=True)
uploaded_file = drive_service.files().create(
    body=file_metadata,
    media_body=media,
    fields='id'
).execute()

print(f"File uploaded with ID: {uploaded_file['id']}")