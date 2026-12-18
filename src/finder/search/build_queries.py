from ..types import QueriesConfig

DEFAULT_SITE = "site:youtube.com/watch"


def build_queries(config: QueriesConfig) -> list[tuple[str, str]]:
    site = config.get("site", DEFAULT_SITE)
    exclude = " ".join(f"-{term}" for term in config.get("exclude", []))
    tools = config.get("tools") or [""]

    pairs = []
    for fmt in config["formats"]:
        for tool in tools:
            found_by = f"{fmt} {tool}".strip()
            pairs.append((f"{found_by} {site} {exclude}".strip(), found_by))

    if config.get("include_articles"):
        for fmt in config["formats"]:
            for tool in tools:
                found_by = f"{fmt} {tool}".strip()
                pairs.append((f"{found_by} youtube {exclude}".strip(), found_by))

    return pairs
