import os
from dataclasses import dataclass

import pandas as pd

from .config import WINDOW_SIZE, MIN_CITY_POPULATION, MIN_GENIUS_COUNT


DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
PROCESSED_DIR = os.path.join(DATA_DIR, "processed")
os.makedirs(PROCESSED_DIR, exist_ok=True)

GENIUSES_PATH = os.path.join(PROCESSED_DIR, "geniuses_by_city_year.csv")
CITY_POP_PATH = os.path.join(PROCESSED_DIR, "city_population_by_year.csv")
OUTPUT_ALL_PATH = os.path.join(PROCESSED_DIR, "city_window_scores.csv")
OUTPUT_TOP_1000_PATH = os.path.join(PROCESSED_DIR, "city_window_scores_top_1000.csv")
OUTPUT_TOP_50_PATH = os.path.join(PROCESSED_DIR, "city_window_scores_top_50.csv")
OUTPUT_TOP_5_PATH = os.path.join(PROCESSED_DIR, "city_window_scores_top_5.csv")


@dataclass
class Window:
    start_year: int
    end_year: int


def assign_window(year: int, window_size: int) -> Window:
    # Define half-open 25-year windows anchored at multiples of window_size from year 0.
    # E.g. year 1500 with size 25 -> window 1500–1524.
    window_index = year // window_size
    start = window_index * window_size
    end = start + window_size - 1
    return Window(start_year=start, end_year=end)


def nearest_population(pop_df: pd.DataFrame, city_qid: str, target_year: int) -> int | None:
    city_data = pop_df[pop_df["city_qid"] == city_qid]
    if city_data.empty:
        return None
    city_data = city_data.sort_values("year")
    # Find the record with minimal absolute distance in years
    city_data["year_diff"] = (city_data["year"] - target_year).abs()
    best = city_data.nsmallest(1, "year_diff")
    if best.empty:
        return None
    return int(best.iloc[0]["population"])


def main() -> None:
    if not os.path.exists(GENIUSES_PATH):
        raise FileNotFoundError(f"Missing {GENIUSES_PATH}. Run process_geniuses.py first.")
    if not os.path.exists(CITY_POP_PATH):
        raise FileNotFoundError(f"Missing {CITY_POP_PATH}. Run process_city_populations.py first.")

    geniuses = pd.read_csv(GENIUSES_PATH)
    city_pop = pd.read_csv(CITY_POP_PATH)

    # Assign windows to geniuses
    windows = geniuses["birth_year"].apply(lambda y: assign_window(int(y), WINDOW_SIZE))
    geniuses["window_start"] = [w.start_year for w in windows]
    geniuses["window_end"] = [w.end_year for w in windows]
    geniuses["window_midpoint"] = (geniuses["window_start"] + geniuses["window_end"]) // 2

    # Aggregate genius counts per city-window
    grouped = (
        geniuses.groupby(
            [
                "birth_place_qid",
                "window_start",
                "window_end",
                "window_midpoint",
            ]
        )["person_qid"]
        .nunique()
        .reset_index()
        .rename(columns={"birth_place_qid": "city_qid", "person_qid": "genius_count"})
    )

    # Attach city and country labels from the population table (one label per city)
    city_meta = (
        city_pop[["city_qid", "city_label", "country_qid", "country_label"]]
        .dropna(subset=["city_qid"])
        .drop_duplicates(subset=["city_qid"])
    )
    grouped = grouped.merge(city_meta, on="city_qid", how="left")

    # Estimate population at window midpoint using nearest available data
    populations = []
    for _, row in grouped.iterrows():
        pop = nearest_population(city_pop, row["city_qid"], int(row["window_midpoint"]))
        populations.append(pop)
    grouped["population_estimate"] = populations

    # Filter out missing or too-small populations and low-count windows
    grouped = grouped.dropna(subset=["population_estimate"])
    grouped["population_estimate"] = grouped["population_estimate"].astype(int)
    grouped = grouped[grouped["population_estimate"] >= MIN_CITY_POPULATION]
    grouped = grouped[grouped["genius_count"] >= MIN_GENIUS_COUNT]

    # Compute geniuses per million
    grouped["geniuses_per_million"] = grouped["genius_count"] / (grouped["population_estimate"] / 1_000_000.0)

    # Rank and save
    grouped = grouped.sort_values("geniuses_per_million", ascending=False).reset_index(drop=True)
    grouped.to_csv(OUTPUT_ALL_PATH, index=False)

    top_1000 = grouped.head(1000)
    top_50 = grouped.head(50)
    top_5 = grouped.head(5)
    top_1000.to_csv(OUTPUT_TOP_1000_PATH, index=False)
    top_50.to_csv(OUTPUT_TOP_50_PATH, index=False)
    top_5.to_csv(OUTPUT_TOP_5_PATH, index=False)

    print(f"Total city-windows after filtering: {len(grouped)}")
    print("Top 5 city-windows by geniuses per million:")
    print(top_5[["city_label", "country_label", "window_start", "window_end", "genius_count", "population_estimate", "geniuses_per_million"]])


if __name__ == "__main__":
    main()
