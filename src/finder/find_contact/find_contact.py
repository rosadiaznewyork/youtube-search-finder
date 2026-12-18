from ..run import Run
from ..types import OutputLead, QualifiedChannel
from .crawl_for_email import crawl_for_email
from .email_regex import find_email
from .pick_website import pick_website


def find_contact(channels: list[QualifiedChannel], run: Run) -> list[OutputLead]:
    leads: list[OutputLead] = []

    for channel in channels:
        email = find_email(channel["description"])
        email_source: str | None = channel["url"]

        if not email:
            website = pick_website(channel["links"])
            if website:
                found = crawl_for_email(website, run)
                if found:
                    email, email_source = found

        if email:
            run.funnel["with_email"] += 1
        else:
            email_source = None

        run.leads[channel["url"]] = {"found_by": channel["found_by"], "email_source": email_source}
        leads.append({
            "channel": channel["name"],
            "url": channel["url"],
            "subs": channel["subscriber_count"],
            "email": email or "",
            "video_url": channel["video_url"],
            "video_title": channel["video_title"],
        })

    run.save_output(leads)
    return leads
