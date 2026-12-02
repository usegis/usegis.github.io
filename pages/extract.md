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

## How a lookup uses it

The extract doesn't replace the street ranges built from public GIS data; it checks them. Each address in the
extract keeps the county's own precinct, and the public ranges fill in everything around it. Where the two agree,
which is nearly everywhere, the published ranges are the same with or without the extract. The extract changes an
answer only where public data put a home in the wrong precinct or missed it, so every residential address the county
knows gets the county's own precinct.

## Sharing accurate data

The staff time involved in processing a street data extract request is likely
a net loss, so some counties post street data as a free download. Running the report after each redraw
and posting the file answers every request at once. [Keeping it current](updates) covers when to post a new one.

[Back](./)
