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

The extract is a check, not a source. The street ranges come from public data: Census address ranges and the
county's own parcels or address points. In most places they look exactly as they would without the extract. What the
extract adds is a guarantee: no address on the county's list gets the wrong precinct. Where public data puts a home
on the wrong side of a precinct line, or misses it, the county's precinct wins.

## Sharing accurate data

The staff time involved in processing a street data extract request is likely
a net loss, so some counties post street data as a free download. Running the report after each redraw
and posting the file answers every request at once. [Keeping it current](updates) covers when to post a new one.

[Back](./)
