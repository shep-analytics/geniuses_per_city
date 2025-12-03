Genius Density by City (1500–2025)
=================================

This repo contains a reproducible experiment that estimates the per-capita
concentration of "geniuses" across cities and 25-year windows from 1500 to 2025,
using Wikidata as the primary data source.

High-level pipeline:
- Download notable individuals from Wikidata with selected "genius" occupations.
- Download historical population data for the corresponding birth cities.
- Aggregate individuals into 25-year windows by birth year.
- Estimate city populations at window midpoints.
- Compute geniuses per million inhabitants for each city-window.
- Rank city-windows and output the top 1000, 50, and 5.

To run the full experiment:
1. Create and activate a Python 3.10+ virtual environment.
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Run the orchestrator:
   - `python src/run_experiment.py`

Outputs will be written under `data/processed/`:
- `city_window_scores_top_1000.csv`
- `city_window_scores_top_50.csv`
- `city_window_scores_top_5.csv`

See `src/` scripts for details, and the final article (to be generated) for an
interpretation of the findings.

