import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    api_base_url: str = os.getenv('API_BASE_URL', 'http://127.0.0.1:8000')
    client_id: str = os.getenv('API_CLIENT_ID', 'demo-client')
    client_secret: str = os.getenv('API_CLIENT_SECRET', 'demo-secret')
    output_dir: str = os.getenv('OUTPUT_DIR', 'output')
    page_size: int = int(os.getenv('PAGE_SIZE', '10'))
    max_pages: int = int(os.getenv('MAX_PAGES', '8'))
    timeout_seconds: int = int(os.getenv('TIMEOUT_SECONDS', '15'))
    proxy_url: str | None = os.getenv('PROXY_URL') or None
