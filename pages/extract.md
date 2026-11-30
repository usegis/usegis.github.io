# Street data extract

Every California elections office can run one report that matches each address with its precinct:
the street data extract, report `SGMJ001` in most counties' election systems, also called the street index,
street guide or street file. No information about specific voters is included. An address-to-precinct lookup
uses these columns: `HouseNumHi`, `HouseNumLo`, `PostDir`, `PrecinctID`, `PreDir`, `StreetName`, `StreetType` and
`Zip`, for example:

```
HouseNumLo,HouseNumHi,StreetName,StreetType,Zip,PrecinctID
701,701,LAUREL,ST,94025,44013
```

[Street ranges](ranges) can be built from public GIS data, such as parcels or address points placed on the precinct
map, and for most counties, they already are. An address tied to a parcel number (APN) is public record, not personal
information. Importing the street data extract simply brings a lookup from about 99.9% to 100%, answering what public
GIS data misses: a brand-new home, a street where the precinct line runs between neighbors, or a large parcel
that a precinct line cuts through.

## Sharing street data

The staff time involved in processing a street data extract request is likely
a net loss, so some counties post street data as a free download. Running the report after each redraw
and posting the file answers every request at once.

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
