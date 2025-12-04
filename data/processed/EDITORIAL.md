# Which City Had the Most Geniuses per Capita?

How does one answer this question?

Certain combinations of place and time feel intuitively dense with brilliance: Florence during the Renaissance, with Michelangelo, Galileo, and Machiavelli; Imperial Vienna with Beethoven, Freud, and Schrödinger. But intuition won't give us a rigorous answer.

**Defining genius.** Wikidata maintains a global biographical corpus of more than 100,000 notable individuals. I pulled everyone tagged with a broad set of “genius-prone” occupations—science, mathematics, engineering, philosophy, history, and a wide swathe of the arts and media: writers, poets, novelists, composers, painters, architects, film directors, actors, and more. I required each person to have at least 10 Wikipedia-language links as a rough notability filter.

For each person, I took their city of birth and assigned them to a 25-year window based on their birth year. Using historical population records from Wikidata, I estimated the city’s population near the midpoint of that window. I then ranked city–period pairs by geniuses per million inhabitants. To avoid rewarding villages that produced a single brilliant outlier, only windows with at least three geniuses and a population above 10,000 made the cut.

In principle, the analysis considers births from antiquity to the present. In practice, the data becomes meaningfully dense from the mid-sixteenth century onward, with the strongest coverage between about 1550 and the late twentieth century.

## The Winner: Rome, 1600–1624

The most genius-dense window in the dataset belongs to Rome in the early seventeenth century. With an estimated 17,000 inhabitants, the city produces 21 individuals who clear the notability and occupation filters—roughly 1,235 geniuses per million inhabitants.

This is Baroque Rome at full tilt: the Rome of Caravaggio and Bernini, of Counter-Reformation patronage and papal commissions, when artists, architects, and composers flocked to the city and worked at a scale unmatched elsewhere in Europe. A relatively modest urban population combined with a concentrated elite of painters, sculptors, architects, and churchmen yields an astonishing per-capita figure.

Rome’s earlier windows also rank highly. The 1575–1599 period appears in the top ten, and even 1550–1574 is not far behind. For several generations, if you wanted to maximize your chances of bumping into a future art-history textbook, Rome was a remarkably good bet.

## The Dutch Golden Age: Haarlem and Delft

If Rome dominates Catholic Europe, the Dutch Golden Age dominates the Protestant north. Haarlem and Delft both place in the top five, with the 1600–1624 window for Haarlem yielding 17 geniuses at a population of about 17,400, and Delft producing 10 at around 12,850 inhabitants.

Haarlem’s high ranking reflects its role as a centre for painting and printing. This is the city of Frans Hals and a school of portraiture and genre painting that helped define Dutch art, alongside printers, engravers, and other artisans who now show up as “visual artists” or “writers” in Wikidata. Delft’s story is similar but smaller and more intense: the town of Vermeer and a cluster of artisans and engineers supported by a prosperous merchant republic.

Per capita, these places look almost implausibly productive. A handful of world-class artists in a town of 15,000–20,000 people makes for a very high density of genius.

## Helsinki, Los Angeles, and the Modern Burst

The broadened dataset still gives Helsinki a starring role. In the 1875–1899 window, a city of roughly 23,000 inhabitants generates 25 notable figures across science, letters, and the arts—about 1,087 geniuses per million. This is late-nineteenth-century Helsinki as a capital in waiting: a small city inside the Russian Empire, undergoing a national cultural awakening, establishing universities and scientific societies, and exporting an impressive share of its talent.

In the twentieth century, a very different kind of genius cluster appears: the rise of the entertainment industry. Los Angeles between 1925 and 1949 posts 242 geniuses at a population of about 319,000, for roughly 758 per million. Once film directors, screenwriters, actors, composers, and other cultural workers are included, LA looks like exactly what it became: the global factory of twentieth-century visual storytelling.

Other American outliers dot the rankings. Oak Park (a Chicago suburb) in the interwar period, Santa Monica and Irvine in the postwar decades, and university-adjacent towns like Ann Arbor all show up with striking per-capita scores. So do Midwestern industrial cities such as Gary and Tulsa when their population was still relatively modest but their industrial and educational institutions were already attracting ambitious migrants.

## The American and Nordic Stories

The broader pattern for the United States and the Nordics is familiar but sharper with a wider definition of genius.

**Boston, 1800–1824** now ranks even higher than before, with 22 geniuses at around 33,800 inhabitants—about 651 per million. This is the city of Edgar Allan Poe and Ralph Waldo Emerson, but also of a wider circle of ministers, essayists, historians, and early scientists who helped build American intellectual life on top of Puritan seriousness and republican ambition.

**Helsinki, 1850–1874**, already strong in the narrower analysis, remains a standout as the city gears up for its 1875–1899 peak. Across those two windows, a relatively small Nordic capital punches far above its weight in science, literature, music, and public life.

On the Nordic frontier, even tiny **Tórshavn** in the Faroe Islands shows up in the late twentieth century once the combination of a literate, highly educated population and stronger national cultural institutions produces a cluster of writers and artists large enough to clear the filters.

## The Missing Metropolises

Where are Paris, London, New York, and Shanghai? The experiment is deliberately per capita. A city that yields 500 geniuses from a population of five million looks less “intense” than a university town that produces a dozen from 20,000. The great metropolises are prolific in absolute terms but diluted by sheer scale.

They do appear in the rankings—Berlin and Amsterdam have several strong windows, and Paris’s central arrondissements look impressive once you isolate them—but they are surrounded by much smaller places whose institutions were unusually productive for a generation or two.

## Biases and Blind Spots

This is a rough-and-ready experiment, not a definitive atlas of human achievement. Its limitations are substantial:

**Operational, not philosophical.** “Genius” here means someone tagged in Wikidata with certain occupations and at least 10 Wikipedia sitelinks. That excludes entire domains—sport, politics, entrepreneurship—and reflects Wikipedia’s editorial biases as much as any objective measure of accomplishment.

**Birthplace ≠ workplace.** Many figures counted for Rome, Haarlem, Göttingen, or Ann Arbor did their most important work in Paris, London, or New York. We’re mapping where geniuses *came from*, not where they *worked*.

**Noisy population data.** Historical population estimates are incomplete, especially before 1800 and outside Europe. The “nearest population” to a given window midpoint may be decades away, and some cities have only a handful of usable data points.

**Uneven coverage.** European and North American figures are far better represented than those from Asia, Africa, and Latin America—particularly before the twentieth century. Genius density in, say, Qing-era China or Mughal India is almost certainly underestimated.

**Small-city volatility.** The per-capita metric can be extreme. A handful of very notable individuals can drive a small city to the top of the table. We mitigate this by requiring at least three geniuses and a minimum population, but the volatility never entirely disappears.

## What the Data Actually Shows

With those caveats in mind, what shines through the noise is the geography of institutions. High genius-per-million windows tend to cluster in three kinds of places:

- **Small but globally connected university towns** (Göttingen, Ann Arbor)
- **Emerging national capitals investing heavily in culture and education** (Rome, Helsinki, Boston)
- **Suburban satellites of major metros** that host elite schools, creative industries, or affluent, educated populations (Oak Park, Neuilly-sur-Seine, Santa Monica, Irvine)

The lesson is less about timeless “national character” and more about infrastructure. Give a modest town a university, a patronage system, or a fast-growing creative industry, and for a few decades its per-capita output of future biographical encyclopaedia entries can rival that of the great capitals.

---

## The Top 50

Here are the top 50 city–25-year-window pairs by estimated geniuses per million inhabitants:

| Rank | City | Country | Window | Geniuses | Pop. (est.) | Per Million |
|---:|---|---|---|---:|---:|---:|
| 1 | Rome | Italy | 1600–1624 | 21 | 17,000 | 1235.3 |
| 2 | Helsinki | Finland | 1875–1899 | 25 | 23,000 | 1087.0 |
| 3 | Haarlem | Netherlands | 1600–1624 | 17 | 17,438 | 974.9 |
| 4 | Delft | Netherlands | 1600–1624 | 10 | 12,850 | 778.2 |
| 5 | Los Angeles | United States | 1925–1949 | 242 | 319,198 | 758.2 |
| 6 | Hedvig Eleonora parish | Sweden | 1875–1899 | 8 | 10,945 | 730.9 |
| 7 | Haarlem | Netherlands | 1575–1599 | 12 | 17,438 | 688.2 |
| 8 | Boston | United States | 1800–1824 | 22 | 33,787 | 651.1 |
| 9 | Rome | Italy | 1575–1599 | 11 | 17,000 | 647.1 |
| 10 | Oak Park | United States | 1925–1949 | 12 | 19,444 | 617.2 |
| 11 | Dallas | United States | 1925–1949 | 26 | 42,639 | 609.8 |
| 12 | Helsinki | Finland | 1850–1874 | 14 | 23,000 | 608.7 |
| 13 | Reykjavík | Iceland | 1950–1974 | 44 | 72,407 | 607.7 |
| 14 | Tulsa | United States | 1900–1924 | 11 | 18,182 | 605.0 |
| 15 | Rome | Italy | 1550–1574 | 10 | 17,000 | 588.2 |
| 16 | Haarlem | Netherlands | 1625–1649 | 10 | 17,438 | 573.5 |
| 17 | Gary | United States | 1925–1949 | 9 | 15,802 | 569.5 |
| 18 | 8th arrondissement of Paris | France | 1875–1899 | 23 | 40,849 | 563.0 |
| 19 | Stepney | United Kingdom | 1925–1949 | 9 | 16,238 | 554.3 |
| 20 | Mount Kisco | United States | 1950–1974 | 6 | 10,877 | 551.6 |
| 21 | Hanover | Germany | 1875–1899 | 13 | 23,761 | 547.1 |
| 22 | San Francisco | United States | 1850–1874 | 31 | 56,802 | 545.8 |
| 23 | Ann Arbor | United States | 1925–1949 | 8 | 14,817 | 539.9 |
| 24 | Ann Arbor | United States | 1900–1924 | 8 | 14,817 | 539.9 |
| 25 | Santa Monica | United States | 1950–1974 | 44 | 83,249 | 528.5 |
| 26 | Yerevan | Armenia | 1900–1924 | 15 | 29,006 | 517.1 |
| 27 | Los Angeles | United States | 1875–1899 | 26 | 50,395 | 515.9 |
| 28 | Hanover | Germany | 1750–1774 | 6 | 11,874 | 505.3 |
| 29 | Neuilly-sur-Seine | France | 1925–1949 | 31 | 62,346 | 497.2 |
| 30 | Philadelphia | United States | 1775–1799 | 14 | 28,522 | 490.8 |
| 31 | Tórshavn | Faroe Islands | 1975–1999 | 6 | 12,461 | 481.5 |
| 32 | Göttingen | Germany | 1750–1774 | 5 | 10,396 | 481.0 |
| 33 | Göttingen | Germany | 1800–1824 | 5 | 10,396 | 481.0 |
| 34 | Berlin | Germany | 1700–1724 | 9 | 19,000 | 473.7 |
| 35 | Cologne | Germany | 1875–1899 | 19 | 40,400 | 470.3 |
| 36 | Zurich | Switzerland | 1875–1899 | 13 | 27,644 | 470.3 |
| 37 | Hanover | Germany | 1850–1874 | 11 | 23,761 | 462.9 |
| 38 | Shusha | Azerbaijan | 1900–1924 | 12 | 26,806 | 447.7 |
| 39 | Englewood | United States | 1950–1974 | 12 | 27,147 | 442.0 |
| 40 | Mannheim | Germany | 1825–1849 | 11 | 25,353 | 433.9 |
| 41 | West Chester | United States | 1975–1999 | 8 | 18,461 | 433.3 |
| 42 | Neuilly-sur-Seine | France | 1950–1974 | 27 | 62,346 | 433.1 |
| 43 | Glen Rock | United States | 1975–1999 | 5 | 11,601 | 431.0 |
| 44 | 8th arrondissement of Paris | France | 1900–1924 | 17 | 40,849 | 416.2 |
| 45 | Jerusalem | Palestine | 1925–1949 | 37 | 90,451 | 409.1 |
| 46 | Amsterdam | Netherlands | 1625–1649 | 22 | 54,000 | 407.4 |
| 47 | Amsterdam | Netherlands | 1575–1599 | 22 | 54,000 | 407.4 |
| 48 | Haarlem | Netherlands | 1550–1574 | 7 | 17,438 | 401.4 |
| 49 | Benton Harbor | United States | 1925–1949 | 4 | 10,038 | 398.5 |
| 50 | Irvine | United States | 1950–1974 | 4 | 10,081 | 396.8 |

