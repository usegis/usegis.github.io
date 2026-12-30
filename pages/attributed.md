# Attributed list

An attributed list is a county's own list of addresses, each with its precinct. Our precinct lookup uses
[street ranges](ranges) that start from public Census data. Placing [address points or parcels](addresses) on a precinct
map can miss some addresses and put others in the wrong precinct, and an attributed list corrects those.

The attributed list is never republished. It is only used to adjust where a precinct starts or ends along a street, or to
add a street missing from Census data.

**Elections Office:** Export one report from the election system, a list of addresses or street ranges with their precincts.
Some counties post this list as a free download, while others send it on request with no fee. The UseGIS policy is to
only use free public data.

- **DFM:** the "Street Extract" report, `SGMJ001`. When the file is too big to email, the [convert page](/convert/)
  turns the extract into a short list of street ranges. Everything runs on your computer, and nothing is uploaded.
- **DIMS:** the "Street Detail Full" report, `300.11`

**GIS or Planning:** Add a precinct column to the address layer the county already publishes, filled in with a spatial
join to the current [precinct map](precincts).

**Best file format:** A live layer, or a CSV, text or Excel export. Any other file works too. A lookup uses the site
address, zip code and precinct, under any column names:

```
SITUS_ADDR,ZIPCODE,PRECINCT_ID
701 Laurel St,94025,44013
```

**Improved accuracy:** An attributed list improves a lookup in counties big and small.

Each percentage is how often a search for an address on the county's list returns the precinct on that list: first
from address points or parcels placed on the precinct map, then from the list itself. Points work well in town. Rural
addresses are harder: a home can sit far back from its road, one road can go by several names, and a large parcel's
middle can fall in the next precinct. Where a list stops just short of 100%, it's usually a road with a different name in
the address points, an incomplete address, a zip code mostly in another county, or an unusual unit number.
Percentages are rounded to the nearest hundredth.

| County | Before | After |
| --- | --- | --- |
| San Francisco (826K) | 99.39% | 100% |
| Tulare (485K) | 95.40% | 100% |
| Mendocino (88K) | 96.04% | 99.88% |
| Calaveras (47K) | 91.83% | 100% |
| Amador (42K) | 94.09% | 100% |
| Siskiyou (42K) | 95.92% | 99.84% |
| Glenn (28K) | 96.25% | 99.99% |
| Colusa (22K) | 91.75% | 99.97% |
| Plumas (19K) | 90.87% | 100% |
| Modoc (8.4K) | 97.50% | 100% |

[Back](./)
