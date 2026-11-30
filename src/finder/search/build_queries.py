from ..types import QueriesConfig


def build_queries(config: QueriesConfig) -> list[tuple[str, str]]:
    """Cross formats x tools into Google queries. Returns (query, found_by)
    pairs — found_by is just the format+tool phrase; query also carries the
    site scope and exclusions."""
    site = config["site"]
    exclude = " ".join(f"-{term}" for term in config["exclude"])

    pairs = []
    for fmt in config["formats"]:
        for tool in config["tools"]:
            found_by = f"{fmt} {tool}"
            pairs.append((f"{found_by} {site} {exclude}".strip(), found_by))
    return pairs
