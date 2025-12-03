import math
import os
from typing import List

import pandas as pd
from tqdm import tqdm

from .wikidata_utils import run_sparql_query, extract_qid
from .config import MIN_YEAR, MAX_YEAR


DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
RAW_DIR = os.path.join(DATA_DIR, "raw")
os.makedirs(RAW_DIR, exist_ok=True)

GENIUSES_PATH = os.path.join(RAW_DIR, "wikidata_geniuses.csv")
OUTPUT_PATH = os.path.join(RAW_DIR, "city_population_wikidata.csv")


def build_population_query(city_qids: List[str]) -> str:
    values = " ".join(f"wd:{qid}" for qid in city_qids)
    query = f"""
    SELECT ?city ?cityLabel ?country ?countryLabel ?population ?pointInTime WHERE {{
      VALUES ?city {{ {values} }}
      ?city p:P1082 ?popStatement .
      ?popStatement ps:P1082 ?population .
      OPTIONAL {{ ?popStatement pq:P585 ?pointInTime . }}
      OPTIONAL {{ ?city wdt:P17 ?country . }}
      FILTER (!BOUND(?pointInTime) || (?pointInTime >= "{MIN_YEAR}-01-01T00:00:00Z"^^xsd:dateTime && ?pointInTime <= "{MAX_YEAR}-12-31T23:59:59Z"^^xsd:dateTime)) .
      SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
    }}
    """
    return query


def fetch_city_populations(city_qids: List[str], batch_size: int = 100) -> pd.DataFrame:
    all_rows: List[dict] = []
    num_batches = math.ceil(len(city_qids) / batch_size)
    for i in tqdm(range(num_batches), desc="Fetching city populations from Wikidata"):
        batch = city_qids[i * batch_size : (i + 1) * batch_size]
        if not batch:
            continue
        query = build_population_query(batch)
        data = run_sparql_query(query)
        bindings = data.get("results", {}).get("bindings", [])
        for b in bindings:
            pop_binding = b.get("population")
            if not pop_binding:
                continue
            # Skip non-literal population bindings (rare, but defensive)
            if pop_binding.get("type") != "literal":
                continue
            try:
                population_value = int(float(pop_binding.get("value")))
            except (TypeError, ValueError):
                continue
            row = {
                "city_qid": extract_qid(b["city"]["value"]),
                "city_label": b.get("cityLabel", {}).get("value"),
                "country_qid": extract_qid(b["country"]["value"]) if "country" in b else None,
                "country_label": b.get("countryLabel", {}).get("value") if "countryLabel" in b else None,
                "population": population_value,
                "point_in_time": b.get("pointInTime", {}).get("value"),
            }
            all_rows.append(row)
    df = pd.DataFrame(all_rows)
    return df


def main() -> None:
    if not os.path.exists(GENIUSES_PATH):
        raise FileNotFoundError(f"Missing geniuses data at {GENIUSES_PATH}. Run download_geniuses.py first.")
    geniuses_df = pd.read_csv(GENIUSES_PATH)
    city_qids = sorted(geniuses_df["birth_place_qid"].dropna().unique().tolist())
    print(f"Found {len(city_qids)} unique cities from geniuses dataset.")
    df = fetch_city_populations(city_qids)
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved {len(df)} city population records to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
