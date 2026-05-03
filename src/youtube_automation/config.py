import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(dotenv_path=Path.cwd() / ".env")

@dataclass
class Settings:
    youtube_client_id: str = os.getenv("YOUTUBE_CLIENT_ID", "")
    youtube_client_secret: str = os.getenv("YOUTUBE_CLIENT_SECRET", "")
    youtube_refresh_token: str = os.getenv("YOUTUBE_REFRESH_TOKEN", "")
    youtube_api_scope: str = os.getenv("YOUTUBE_API_SCOPE", "https://www.googleapis.com/auth/youtube.upload")
    youtube_channel_id: str = os.getenv("YOUTUBE_CHANNEL_ID", "")
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")

    @property
    def is_complete(self) -> bool:
        return all([
            self.youtube_client_id,
            self.youtube_client_secret,
            self.youtube_refresh_token,
            self.youtube_channel_id,
            self.openai_api_key,
        ])

settings = Settings()
