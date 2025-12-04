import math
import os
from typing import List

import pandas as pd
from tqdm import tqdm

from .config import GENIUS_OCCUPATION_QIDS, MIN_YEAR, MAX_YEAR, MIN_SITELINKS
from .wikidata_utils import run_sparql_query, extract_qid


DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
RAW_DIR = os.path.join(DATA_DIR, "raw")
os.makedirs(RAW_DIR, exist_ok=True)

OUTPUT_PATH = os.path.join(RAW_DIR, "wikidata_geniuses.csv")


def build_genius_query(start_year: int, end_year: int, limit: int, offset: int) -> str:
    occupations_values = " ".join(f"wd:{qid}" for qid in GENIUS_OCCUPATION_QIDS)
    # Use an exclusive upper bound on the end year to keep ranges simple.
    end_year_exclusive = end_year + 1
    query = f"""
    SELECT ?person ?birthDate ?birthPlace ?country ?sitelinks WHERE {{
      ?person wdt:P31 wd:Q5 .
      ?person wdt:P106 ?occupation .
      VALUES ?occupation {{ {occupations_values} }}
      ?person wdt:P569 ?birthDate .
      FILTER (?birthDate >= "{start_year}-01-01T00:00:00Z"^^xsd:dateTime && ?birthDate < "{end_year_exclusive}-01-01T00:00:00Z"^^xsd:dateTime) .
      ?person wdt:P19 ?birthPlace .
      OPTIONAL {{ ?birthPlace wdt:P17 ?country . }}
      ?person wikibase:sitelinks ?sitelinks .
      FILTER (?sitelinks >= {MIN_SITELINKS}) .
    }}
    LIMIT {limit}
    OFFSET {offset}
    """
    return query


def fetch_geniuses(batch_size: int = 2000, year_step: int = 100) -> pd.DataFrame:
    """
    Fetch geniuses from Wikidata in batches over successive birth-year ranges
    and return a DataFrame.
    """
    all_rows: List[dict] = []
    year_ranges = []
    y = MIN_YEAR
    while y <= MAX_YEAR:
        end_y = min(y + year_step - 1, MAX_YEAR)
        year_ranges.append((y, end_y))
        y = end_y + 1

    for start_year, end_year in tqdm(year_ranges, desc="Fetching geniuses by birth-year segments"):
        offset = 0
        while True:
            query = build_genius_query(start_year=start_year, end_year=end_year, limit=batch_size, offset=offset)
            data = run_sparql_query(query)
            bindings = data.get("results", {}).get("bindings", [])
            if not bindings:
                break
            for b in bindings:
                row = {
                    "person_qid": extract_qid(b["person"]["value"]),
                    "person_label": None,
                    "birth_date": b.get("birthDate", {}).get("value"),
                    "birth_place_qid": extract_qid(b["birthPlace"]["value"]),
                    "birth_place_label": None,
                    "country_qid": extract_qid(b["country"]["value"]) if "country" in b else None,
                    "country_label": None,
                    "sitelinks": int(b.get("sitelinks", {}).get("value", 0)),
                }
                all_rows.append(row)
            if len(bindings) < batch_size:
                break
            offset += batch_size
    df = pd.DataFrame(all_rows)
    return df


def main() -> None:
    df = fetch_geniuses()
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved {len(df)} genius records to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
