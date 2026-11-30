from ..types import QueriesConfig


def niche_keywords(config: QueriesConfig) -> set[str]:
    """Derived entirely from queries.json — an explicit niche_keywords list
    if given, plus tool names as a free signal. Empty if neither is set,
    which tells passes_fit() to skip the niche check rather than reject
    everything."""
    explicit = {kw.lower() for kw in config.get("niche_keywords", [])}
    from_tools = {tool.strip('"').lower() for tool in config.get("tools", [])}
    return explicit | from_tools
