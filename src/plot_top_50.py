import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def build_bar_chart(
    csv_path: Path,
    output_path: Path,
    top_n: int = 50,
) -> None:
    df = pd.read_csv(csv_path)
    df = df.head(top_n).copy()

    # Build a compact label: City (window)
    df["window_label"] = df["window_start"].astype(int).astype(str) + "–" + df["window_end"].astype(int).astype(str)
    df["label"] = df["city_label"] + " (" + df["window_label"] + ")"

    # Sort so the highest value appears at the top of the chart
    df = df.sort_values("geniuses_per_million", ascending=True)

    height = 0.35 * len(df) + 1.5
    width = 12

    fig, ax = plt.subplots(figsize=(width, height))

    # Highlight top 3 in a different color
    colors = ["#1f77b4"] * len(df)
    if len(df) >= 3:
        # indices of top 3 in ascending-sorted frame
        top3_idx = df["geniuses_per_million"].nlargest(3).index
        for i, idx in enumerate(df.index):
            if idx in top3_idx:
                colors[i] = "#d62728"

    ax.barh(
        df["label"],
        df["geniuses_per_million"],
        color=colors,
    )

    ax.set_xlabel("Geniuses per million inhabitants (per 25-year window)")
    ax.set_ylabel("")
    ax.set_title(f"Top {len(df)} city–periods by genius density")

    # Add value labels on the bars
    for i, (val, label) in enumerate(zip(df["geniuses_per_million"], df["label"])):
        ax.text(
            val + max(df["geniuses_per_million"]) * 0.01,
            i,
            f"{val:.0f}",
            va="center",
            ha="left",
            fontsize=8,
        )

    ax.grid(axis="x", linestyle="--", alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)

    plt.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=200)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Plot top city–period genius density as a bar chart.")
    parser.add_argument(
        "--top-n",
        type=int,
        default=50,
        help="Number of top city–periods to include (default: 50)",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="data/processed/top_50_genius_cities_twitter.png",
        help="Output image path (default: data/processed/top_50_genius_cities_twitter.png)",
    )
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    csv_path = root / "data" / "processed" / "city_window_scores_top_50.csv"
    output_path = root / args.output

    build_bar_chart(csv_path=csv_path, output_path=output_path, top_n=args.top_n)
    print(f"Saved bar chart to {output_path}")


if __name__ == "__main__":
    main()

