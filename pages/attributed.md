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

**More accuracy:** The county's own address-to-precinct mapping is more accurate than placing address points on a
precinct map.

Each percentage is how often a search for an address in the county's own records returns the correct precinct, before and
after the county provided a list. The other searches return no precinct, or the wrong one, in cases where the address is
missing from public data, the precinct map has since changed, or the home is right beside a precinct line.

| County | Before | After |
| --- | --- | --- |
| Mendocino (88K) | 95.71% | 99.87% |
| Plumas (19K) | 91.00% | 99.84% |
| San Mateo (744K) | 97.67% | 99.99% |
| Santa Cruz (259K) | 98.02% | 99.76% |
| Siskiyou (42K) | 91.94% | 99.80% |

The improvement is greatest in the more rural counties. These counties and others provide attributed addresses free of
charge, as a download or&nbsp;on&nbsp;request.

After each redraw, the list needs [an update](updates).

[Back](./)
