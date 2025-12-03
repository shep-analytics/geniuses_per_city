import os
from datetime import datetime

import pandas as pd

from .config import MIN_YEAR, MAX_YEAR


DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
RAW_DIR = os.path.join(DATA_DIR, "raw")
PROCESSED_DIR = os.path.join(DATA_DIR, "processed")
os.makedirs(PROCESSED_DIR, exist_ok=True)

INPUT_PATH = os.path.join(RAW_DIR, "city_population_wikidata.csv")
OUTPUT_PATH = os.path.join(PROCESSED_DIR, "city_population_by_year.csv")


def extract_year(date_str: str | None) -> int | None:
    if not isinstance(date_str, str) or not date_str:
        return None
    try:
        return datetime.fromisoformat(date_str.replace("Z", "+00:00")).year
    except Exception:
        return None


def main() -> None:
    if not os.path.exists(INPUT_PATH):
        raise FileNotFoundError(f"Missing city population data at {INPUT_PATH}. Run download_city_populations.py first.")
    df = pd.read_csv(INPUT_PATH)
    df["year"] = df["point_in_time"].apply(extract_year)
    df = df.dropna(subset=["city_qid", "population"])
    # If year is missing, drop for now; we cannot sensibly time-align it
    df = df.dropna(subset=["year"])
    df["year"] = df["year"].astype(int)
    df = df[(df["year"] >= MIN_YEAR) & (df["year"] <= MAX_YEAR)]
    # For each city-year, keep the latest statement (arbitrary but consistent)
    df = df.sort_values(["city_qid", "year"])
    df = df.drop_duplicates(subset=["city_qid", "year"], keep="last")
    out = df[
        [
            "city_qid",
            "city_label",
            "country_qid",
            "country_label",
            "year",
            "population",
        ]
    ].copy()
    out.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved processed city population data with {len(out)} rows to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

