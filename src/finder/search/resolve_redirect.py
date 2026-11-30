from urllib.parse import urlparse

import requests

GOOGLE_REDIRECT_HOSTS = {"www.google.com", "google.com"}
GOOGLE_REDIRECT_PATH = "/goto"


def resolve_redirect(url: str) -> str:
    parsed = urlparse(url)
    if parsed.netloc not in GOOGLE_REDIRECT_HOSTS or parsed.path != GOOGLE_REDIRECT_PATH:
        return url
    try:
        with requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15, stream=True) as response:
            return response.url
    except requests.RequestException:
        return url
