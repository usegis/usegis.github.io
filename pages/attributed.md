# Attributed addresses

An attributed address is a site address with its precinct, so a lookup can give the county's own answer. Either office
can provide them.

## From Elections

Run the election system's street guide, also called the street data extract, street file or street detail:

- DFM (EIMS): Street Extract, `SGMJ001`
- DIMS: Street Detail Full, 300.11

On any other system, extract a list of addresses or street ranges, each with its precinct.

## From GIS or Planning

Add a precinct column to the address layer the county already publishes, filled in with a spatial join to the current
[precinct map](precincts).

## File format

A live layer or any file works, and a CSV, text or Excel export is ideal. A lookup uses the site address, zipcode and
precinct, under any column names:

```
SITUS_ADDR,ZIPCODE,PRECINCT_ID
701 Laurel St,94025,44013
```

The address can be in one column or several. One row for each address and one row for each street range work equally
well. [Keeping it current](updates) covers what to do after each redraw.

[Back](./)
