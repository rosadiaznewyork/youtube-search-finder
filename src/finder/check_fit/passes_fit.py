from decodo.types import ChannelResult

from ..types import Filters
from .parse_count import parse_count
from .parse_relative_age import parse_relative_age_days


def passes_fit(channel: ChannelResult, filters: Filters, keywords: set[str]) -> bool:
    subs = parse_count(channel.get("subscriber_count", "0"))
    if not (filters["min_subs"] <= subs <= filters["max_subs"]):
        return False

    if keywords:
        description = channel.get("description", "").lower()
        if not any(keyword in description for keyword in keywords):
            return False

    videos = channel.get("videos", [])
    if videos:
        age_days = parse_relative_age_days(videos[0].get("upload_date_relative", ""))
        if age_days is not None and age_days > filters["max_days_since_upload"]:
            return False

    return True
