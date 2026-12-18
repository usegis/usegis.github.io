# Attributed addresses

Although there are ways to derive an address-to-precinct mapping, extracting it directly from the county's official
source is the best option. Either Elections or GIS can provide it, as a list of site addresses, each with its precinct.

**Elections:** Run the election system's street guide, also called the street data extract, street file or street index.
In DFM's EIMS it's the Street Extract, `SGMJ001`, and in DIMS it's Street Detail Full, 300.11. On any other system,
extract a list of addresses or street ranges, each with its precinct.

**GIS or Planning:** Add a precinct column to the address layer the county already publishes, filled in with a spatial
join to the current [precinct map](precincts).

**File format:** A live layer or any file works, and a CSV, text or Excel export is ideal. A lookup uses the site
address, zipcode and precinct, under any column names:

```
SITUS_ADDR,ZIPCODE,PRECINCT_ID
701 Laurel St,94025,44013
```

**What it adds:** The share of addresses that get the county's own precinct, before and after each county shared its
list:

| County | Population | Before | After |
| --- | --- | --- | --- |
| Plumas | 19K | 91.0% | 99.8% |
| Siskiyou | 42K | 91.9% | 99.8% |
| Mendocino | 88K | 95.7% | 99.9% |
| Santa Cruz | 259K | 98.0% | 99.8% |
| San Mateo | 744K | 97.7% | 100% |

[Keeping it current](updates) covers what to do after each redraw.

[Back](./)
