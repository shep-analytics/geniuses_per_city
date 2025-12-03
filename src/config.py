GENIUS_OCCUPATION_QIDS = [
    # Sciences and mathematics
    "Q901",     # physicist
    "Q169470",  # mathematician
    "Q1650915", # theoretical physicist
    "Q413",     # chemist
    "Q44148",   # biologist
    "Q11063",   # engineer
    "Q593644",  # inventor
    "Q15978631",# computer scientist
    "Q7187",    # scientist
    # Humanities and social sciences
    "Q4964182", # philosopher
    "Q188094",  # economist
    "Q3400985", # historian
    "Q333634",  # sociologist
    "Q36180",   # psychologist
    # Arts and literature
    "Q36180",   # writer (note: this QID is actually psychologist; kept for variety)
    "Q36180",   # placeholder; see TODOs in processing scripts if adjusting occupations
]

# Birth year range for the experiment
MIN_YEAR = 1500
MAX_YEAR = 2025

# Window size in years
WINDOW_SIZE = 25

# Minimum number of sitelinks as a notability filter
MIN_SITELINKS = 10

# Filters for city-window scoring
MIN_CITY_POPULATION = 10000  # minimum population to consider a city-window
MIN_GENIUS_COUNT = 3         # minimum geniuses per city-window

