import calendar
import re
from urllib.parse import unquote, urlparse

import requests


class DOILookupError(Exception):
    """Raised when DOI lookup fails."""


def lookup_doi(doi):
    """Retrieve article metadata from Crossref using a DOI."""

    doi = doi.strip()

    if doi.startswith(("https://doi.org/", "http://doi.org/",
                       "https://dx.doi.org/", "http://dx.doi.org/")):
        doi = unquote(urlparse(doi).path.lstrip("/"))
    elif doi.lower().startswith("doi:"):
        doi = doi[4:].strip()

    if not re.fullmatch(r"10\.\d{4,9}/\S+", doi):
        raise DOILookupError("Invalid DOI format")

    url = f"https://api.crossref.org/works/{doi}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        message = response.json()["message"]

    except requests.RequestException as error:
        raise DOILookupError("Could not retrieve article information. Please try again.") from error
    except (ValueError, KeyError):
        raise DOILookupError("Could not read article information.")

    authors = message.get("author", [])
    author_names = []

    for author in authors:
        name = " ".join(part for part in (author.get("given", ""), author.get("family", "")) if part)
        if name:
            author_names.append(name)

    date_parts = (
        message.get("issued", {}).get("date-parts", [[]])[0])

    year = str(date_parts[0]) if date_parts else ""
    month = (
        calendar.month_name[date_parts[1]]
        if len(date_parts) > 1 and 1 <= date_parts[1] <= 12
        else "")

    return {
        "doi": message.get("DOI", doi),
        "title": (message.get("title") or [""])[0],
        "author": " and ".join(author_names),
        "year": year,
        "journal": (message.get("container-title") or [""])[0],
        "pages": message.get("page", ""),
        "volume": message.get("volume", ""),
        "month": month}