# Attributed addresses

Although there are ways to derive an address-to-precinct mapping, extracting it directly from the county's official
source is the best option. Either the Elections Office or GIS can provide a list of site addresses, each with its precinct.

**Elections Office:** Run the election system's street guide, also called the street data extract, street file or street
index:

- **DFM's EIMS:** Street Extract, `SGMJ001`
- **DIMS:** Street Detail Full, 300.11
- **Others:** A list of addresses or street ranges, each with its precinct

**GIS or Planning:** Add a precinct column to the address layer the county already publishes, filled in with a spatial
join to the current [precinct map](precincts).

**Best file format:** A live layer, or a CSV, text or Excel export. Any other file works too. A lookup uses the site
address, zipcode and precinct, under any column names:

```
SITUS_ADDR,ZIPCODE,PRECINCT_ID
701 Laurel St,94025,44013
```

**Improved accuracy:** The county's own address-to-precinct mapping is more accurate than placing address points on a
precinct map. This table shows the difference attributed addresses make in counties that provide them.

Each percentage is how often a search for an address in the county's own records returns the correct precinct: first with
parcels or address points alone, then with the county's attributed list. The biggest improvements are in rural counties.
Counties that don't reach 100% even with attributed addresses may have roads with one name in the county's list and
another in its address points.

| County | Before | After |
| --- | --- | --- |
| San Francisco (826K) | 99.39% | 100% |
| San Mateo (744K) | 97.85% | 100% |
| Monterey (434K) | 97.38% | 100% |
| Santa Cruz (259K) | 98.20% | 100% |
| El Dorado (192K) | 97.34% | 100% |
| Mendocino (88K) | 95.71% | 99.87% |
| Tehama (65K) | 97.60% | 99.84% |
| Siskiyou (42K) | 91.94% | 99.80% |
| Plumas (19K) | 90.85% | 100% |
| Inyo (18K) | 98.11% | 100% |

[Back](./)
