from ..types import QueriesConfig

NICHE_KEYWORDS = {"edit", "editing", "editor"}


def niche_keywords(config: QueriesConfig) -> set[str]:
    return NICHE_KEYWORDS | {tool.strip('"').lower() for tool in config["tools"]}
