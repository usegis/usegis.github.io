# Attributed addresses

Some counties keep each address's precinct right on the address layer GIS already publishes. Elections doesn't run a
report or answer requests: GIS adds one column, and every lookup reads the county's own precinct for each address.

The address layer the county already has, with one more column:

```
APN,SITUS_ADDR,ZIPCODE,PRECINCT_ID
062390600,601-701 Laurel St,94025,44013
```

## Use existing GIS systems

GIS places each address on the current [precinct map](precincts) and writes its precinct into the new column, a
spatial join most GIS systems do in one step. After each redraw, Elections sends GIS the new precinct map, and GIS runs
the join again. Where an address lands in the wrong precinct, such as a parcel a precinct line cuts through, Elections
can correct it on the layer.

## Sharing accurate data

Elections hands the work to GIS, which already keeps the layer. Nothing comes from the election system or the voter
file. Every lookup, the county's own included, gives the county's answer, and no one has to ask for a file.

## Keeping it current

Precinct lines can change at any time, but what matters is that the data is right in the months before each primary
and general election.

- **[Street data extract](extract):** Monterey and San Francisco post the file. Each file is dated, so it's clear when
  it's out of date: run the report and post a new one after each redraw.
- **[Attributed addresses](attributed):** Inyo, San Benito and Trinity keep each address's precinct on their address
  layer. A live layer looks current whether it is or not, so the join has to be run again after each redraw, by
  whoever keeps the layer, not only the person who set it up.

Both together are best: load the street data extract onto the address layer after each redraw.

[Back](./)
