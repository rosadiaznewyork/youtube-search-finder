from ..types import QueriesConfig


def niche_keywords(config: QueriesConfig) -> set[str]:
    explicit = {kw.lower() for kw in config.get("niche_keywords", [])}
    from_tools = {tool.strip('"').lower() for tool in config.get("tools", [])}
    return explicit | from_tools
