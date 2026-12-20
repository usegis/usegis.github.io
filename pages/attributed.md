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

**Improved accuracy:** A list of addresses with their precincts is more accurate than placing address points on a precinct
map. This table shows the difference attributed addresses make in counties that provide them.

Each percentage is how often a search for an address on the county's list returns the precinct on that list: first with
parcels or address points alone, then with the list itself. The biggest improvements are in rural counties. Counties
that don't reach 100% even with attributed addresses may have roads with one name in the county's list and another in its
address points. They may also have entries without a full address, missing or mistyped zip codes, or house numbers with a
misplaced letter and no Apt or Suite prefix.

| County | Before | After |
| --- | --- | --- |
| San Francisco (826K) | 99.39% | 100% |
| San Mateo (744K) | 97.87% | 100% |
| Monterey (434K) | 97.41% | 100% |
| Santa Cruz (259K) | 98.21% | 100% |
| El Dorado (192K) | 97.35% | 100% |
| Mendocino (88K) | 95.79% | 99.88% |
| Tehama (65K) | 97.73% | 99.98% |
| Siskiyou (42K) | 91.94% | 99.77% |
| Plumas (19K) | 90.87% | 100% |
| Inyo (18K) | 98.12% | 100% |

[Back](./)
