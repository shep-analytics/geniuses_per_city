import os
from datetime import datetime

import pandas as pd

from .config import MIN_YEAR, MAX_YEAR


DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
RAW_DIR = os.path.join(DATA_DIR, "raw")
PROCESSED_DIR = os.path.join(DATA_DIR, "processed")
os.makedirs(PROCESSED_DIR, exist_ok=True)

INPUT_PATH = os.path.join(RAW_DIR, "wikidata_geniuses.csv")
OUTPUT_PATH = os.path.join(PROCESSED_DIR, "geniuses_by_city_year.csv")


def extract_year(date_str: str) -> int | None:
    try:
        return datetime.fromisoformat(date_str.replace("Z", "+00:00")).year
    except Exception:
        return None


def main() -> None:
    if not os.path.exists(INPUT_PATH):
        raise FileNotFoundError(f"Missing geniuses data at {INPUT_PATH}. Run download_geniuses.py first.")
    df = pd.read_csv(INPUT_PATH)
    df["birth_year"] = df["birth_date"].astype(str).apply(extract_year)
    df = df.dropna(subset=["birth_place_qid", "birth_year"])
    df = df[(df["birth_year"] >= MIN_YEAR) & (df["birth_year"] <= MAX_YEAR)]
    # Keep one row per person-city-year (if multiple occupations, deduplicate)
    df = df.drop_duplicates(subset=["person_qid", "birth_place_qid", "birth_year"])
    out = df[
        [
            "person_qid",
            "birth_place_qid",
            "birth_year",
        ]
    ].copy()
    out.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved processed geniuses data with {len(out)} rows to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
