GENIUS_OCCUPATION_QIDS = [
    # Sciences and mathematics
    "Q169470",   # physicist
    "Q170790",   # mathematician
    "Q593644",   # chemist
    "Q864503",   # biologist
    "Q11063",    # astronomer
    "Q81096",    # engineer
    "Q205375",   # inventor
    "Q82594",    # computer scientist
    "Q901",      # scientist
    # Humanities and social sciences
    "Q4964182",  # philosopher
    "Q188094",   # economist
    "Q201788",   # historian
    "Q2306091",  # sociologist
    "Q212980",   # psychologist
    "Q16063546", # historian of science
    # Literature and criticism
    "Q36180",    # writer
    "Q6625963",  # novelist
    "Q49757",    # poet
    "Q214917",   # playwright
    "Q1930187",  # journalist
    "Q11774202", # essayist
    "Q4263842",  # literary critic
    # Music and performing arts
    "Q36834",    # composer
    "Q158852",   # conductor
    "Q639669",   # musician
    "Q486748",   # pianist
    "Q1259917",  # violinist
    "Q177220",   # singer
    "Q753110",   # songwriter
    # Visual arts, film, and related
    "Q1028181",  # painter
    "Q1281618",  # sculptor
    "Q42973",    # architect
    "Q33231",    # photographer
    "Q2526255",  # film director
    "Q3282637",  # film producer
    "Q33999",    # actor
    "Q2259451",  # stage actor
    "Q3391743",  # visual artist
]

# Birth year range for the experiment
# Use a very early minimum to effectively cover all recorded history.
MIN_YEAR = -1000
MAX_YEAR = 2025

# Window size in years
WINDOW_SIZE = 25

# Minimum number of sitelinks as a notability filter
# (kept at 10 here to keep the dataset size and Wikidata query time manageable)
MIN_SITELINKS = 10

# Filters for city-window scoring
MIN_CITY_POPULATION = 10000  # minimum population to consider a city-window
MIN_GENIUS_COUNT = 3         # minimum geniuses per city-window
