# Street data extract

Every California elections office can run one report that matches each address with its precinct:
the street data extract, report `SGMJ001` in most counties' election systems, also called the street index,
street guide, street file or street extract. It includes no names or voter records. Each row also counts the
voters at that address; a lookup doesn't need those counts, and they can be left off. An address-to-precinct lookup
uses these columns: `HouseNumHi`, `HouseNumLo`, `PostDir`, `PrecinctID`, `PreDir`, `StreetName`, `StreetSuffix` and
`Zip`, for example:

```
HouseNumLo,HouseNumHi,StreetName,StreetSuffix,Zip,PrecinctID
701,701,LAUREL,ST,94025,44013
```

A county on another election system can send its own list of street ranges with their precincts instead; it works
just as well.

[Street ranges](ranges) can be built from public GIS data, such as parcels or address points placed on the precinct
map, and for most counties, they already are. An address tied to a parcel number (APN) is public record, not personal
information. In the counties checked so far, public data alone gives the county's own precinct for 91 to 99 of every
100 addresses, and most of the rest get no answer rather than a wrong one. The extract settles those: a brand-new home, a street where the
precinct line runs between neighbors, or a large parcel that a precinct line cuts through.

## How a lookup uses it

Each address on the county's list gets the county's precinct. Public data, such as Census address ranges and the
county's parcels or address points, fills in what the list leaves out, like businesses. The extract itself is never
posted; only the street ranges built from it are.

## Sharing accurate data

The staff time involved in processing a street data extract request is likely
a net loss, so some counties post street data as a free download. Running the report after each redraw
and posting the file answers every request at once. [Keeping it current](updates) covers when to post a new one.

[Back](./)
