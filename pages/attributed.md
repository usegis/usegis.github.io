# Attributed addresses

Our precinct lookup uses [street ranges](ranges) generated from a list of addresses, each with its precinct. We can place
address points or parcels on a precinct map to build that list, but this approach can miss some addresses and put others
in the wrong precinct. The best source for this list is the county Elections Office or GIS/Planning.

**Elections Office:** Run the election system's street guide, also called the street data extract, street file or street
index:

- **DFM's EIMS:** Street Extract, `SGMJ001`
- **DIMS:** Street Detail Full, 300.11
- **Others:** A list of addresses or street ranges, each with its precinct

**GIS or Planning:** Add a precinct column to the address layer the county already publishes, filled in with a spatial
join to the current [precinct map](precincts).

**Best file format:** A live layer, or a CSV, text or Excel export. Any other file works too. A lookup uses the site
address, zip code and precinct, under any column names:

```
SITUS_ADDR,ZIPCODE,PRECINCT_ID
701 Laurel St,94025,44013
```

**Improved accuracy:** This table shows how much attributed addresses can improve a lookup, from big counties to small.
Some reach 100%. Each county provides this data at no charge.

Each percentage is how often a search for an address on the county's list returns the precinct on that list: first
from address points or parcels placed on the precinct map, then from the list itself. Placing points on a map works well
in town. Rural addresses are harder: a home can sit far back from the road it's numbered on, one road can go by several
names, and a large parcel's middle can fall in the next precinct. That's where the list helps most. Where a list stops
just short of 100%, it's usually a road named one way in the list and another in the address points, an entry without a
full address or zip code, a zip code mostly in another county, or an apartment or suite number written an unusual way.
Percentages are rounded to the nearest hundredth.

| County | Before | After |
| --- | --- | --- |
| San Francisco (826K) | 99.39% | 100% |
| San Mateo (744K) | 97.87% | 100% |
| Tulare (485K) | 95.40% | 100% |
| Placer (442K) | 97.63% | 100% |
| El Dorado (192K) | 97.35% | 100% |
| Mendocino (88K) | 95.79% | 99.88% |
| Siskiyou (42K) | 91.98% | 99.84% |
| Colusa (22K) | 91.75% | 99.97% |
| Plumas (19K) | 90.87% | 100% |
| Inyo (18K) | 98.12% | 100% |

[Back](./)
