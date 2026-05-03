import os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from youtube_automation.config import settings


def _build_youtube_client():
    if not settings.is_complete:
        raise RuntimeError("YouTube configuration is incomplete. Check .env values.")

    credentials = Credentials(
        token=None,
        refresh_token=settings.youtube_refresh_token,
        client_id=settings.youtube_client_id,
        client_secret=settings.youtube_client_secret,
        token_uri="https://oauth2.googleapis.com/token",
        scopes=[settings.youtube_api_scope],
    )

    return build("youtube", "v3", credentials=credentials)


def upload_video(video_file: str, title: str, description: str, tags: list[str], privacy_status: str = "private") -> dict:
    youtube = _build_youtube_client()

    request_body = {
        "snippet": {
            "title": title,
            "description": description,
            "tags": tags,
            "categoryId": "22",
        },
        "status": {
            "privacyStatus": privacy_status,
        },
    }

    media = MediaFileUpload(video_file, chunksize=-1, resumable=True)
    request = youtube.videos().insert(
        part=",".join(request_body.keys()),
        body=request_body,
        media_body=media,
    )

    response = request.execute()
    return response
