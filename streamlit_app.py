import streamlit as st
import os
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/presentations.readonly"]

st.set_page_config(page_title="Slides Viewer", layout="wide")
st.title("📊 Google Slides Viewer")

PRESENTATION_ID = "1FzBf0xRdZTZXJzmR7r8q0nvhazDdE54xUYZCsJZInCw"

def authenticate():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds:
        flow = InstalledAppFlow.from_client_secrets_file(
            "credentials.json", SCOPES
        )
        creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return creds

def get_slides():
    creds = authenticate()
    service = build("slides", "v1", credentials=creds)
    presentation = service.presentations().get(
        presentationId=PRESENTATION_ID
    ).execute()
    return presentation.get("slides")

slides = get_slides()

for i, slide in enumerate(slides):
    st.markdown(f"---")
    st.header(f"Slide {i+1}")

    for element in slide.get("pageElements", []):
        if "shape" in element and "text" in element["shape"]:
            text_elements = element["shape"]["text"]["textElements"]
            text_content = ""

            for t in text_elements:
                if "textRun" in t:
                    text_content += t["textRun"].get("content", "")

            if text_content.strip():
                st.write(text_content)
