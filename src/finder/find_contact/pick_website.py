from urllib.parse import urlparse

SOCIAL_HOSTS = {
    "twitter.com",
    "x.com",
    "instagram.com",
    "facebook.com",
    "tiktok.com",
    "discord.gg",
    "discord.com",
    "reddit.com",
    "linkedin.com",
    "threads.net",
    "patreon.com",
    "twitch.tv",
    "youtube.com",
    "pinterest.com",
    "linktr.ee",
    "snapchat.com",
    "topmate.io",
    "buymeacoffee.com",
    "ko-fi.com",
    "gumroad.com",
    "beacons.ai",
    "stan.store",
}


def pick_website(links: list[dict[str, str]]) -> str | None:
    for link in links:
        url = link.get("url", "")
        if not url:
            continue
        if not url.startswith(("http://", "https://")):
            url = f"https://{url}"

        host = urlparse(url).netloc.lower()
        if host.startswith("www."):
            host = host[4:]
        if host not in SOCIAL_HOSTS:
            return url
    return None
