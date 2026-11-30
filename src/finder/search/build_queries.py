from ..types import QueriesConfig

DEFAULT_SITE = "site:youtube.com/watch"


def build_queries(config: QueriesConfig) -> list[tuple[str, str]]:
    """Cross formats x tools into Google queries. Returns (query, found_by)
    pairs — found_by is just the format+tool phrase; query also carries the
    site scope and exclusions. tools/exclude/site are all optional: with no
    tools, formats are used on their own (one axis instead of a cross)."""
    site = config.get("site", DEFAULT_SITE)
    exclude = " ".join(f"-{term}" for term in config.get("exclude", []))
    tools = config.get("tools") or [""]

    pairs = []
    for fmt in config["formats"]:
        for tool in tools:
            found_by = f"{fmt} {tool}".strip()
            pairs.append((f"{found_by} {site} {exclude}".strip(), found_by))
    return pairs
