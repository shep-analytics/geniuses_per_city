import time
from typing import Dict, Any

import requests

WIKIDATA_SPARQL_URL = "https://query.wikidata.org/sparql"
USER_AGENT = "geniuses-per-city-experiment/0.1 (https://github.com/openai)"


def run_sparql_query(query: str, sleep_seconds: float = 1.0, max_retries: int = 3) -> Dict[str, Any]:
    """
    Run a SPARQL query against the Wikidata endpoint and return the parsed JSON.
    Includes simple retry logic and a small sleep between queries to be polite
    to the public service.
    """
    headers = {
        "Accept": "application/sparql-results+json",
        "User-Agent": USER_AGENT,
    }
    last_exc: Exception | None = None
    for attempt in range(max_retries):
        try:
            response = requests.get(
                WIKIDATA_SPARQL_URL,
                params={"query": query},
                headers=headers,
                timeout=120,
            )
            time.sleep(sleep_seconds)
            response.raise_for_status()
            return response.json()
        except Exception as exc:  # broad catch is acceptable for retry loop
            last_exc = exc
            backoff = sleep_seconds * (2 ** attempt)
            time.sleep(backoff)
    if last_exc is not None:
        raise last_exc
    raise RuntimeError("run_sparql_query failed without raising an exception")


def extract_qid(iri: str) -> str:
    """
    Extract the QID (e.g. 'Q42') from a full Wikidata entity IRI.
    """
    return iri.rsplit("/", 1)[-1]
