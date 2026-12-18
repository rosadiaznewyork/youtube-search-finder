from typing import Literal, TypedDict

YoutubeSearchOptions = TypedDict(
    "YoutubeSearchOptions",
    {
        "upload_date": Literal["today", "last_hour", "this_week", "this_month", "this_year"],
        "type": Literal["video", "channel", "playlist", "movie"],
        "duration": str,
        "sort_by": Literal["rating", "relevance", "view_count", "upload_date"],
        "live": bool,
        "4k": bool,
        "hd": bool,
        "subtitles": bool,
        "creative_commons": bool,
        "360": bool,
        "vr180": bool,
        "3d": bool,
        "hdr": bool,
        "location": bool,
        "purchased": bool,
    },
    total=False,
)
