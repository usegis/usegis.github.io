# Street data extract

Every California elections office can run one report that matches each address with its precinct:
the street data extract, report `SGMJ001` in most counties' election systems, also called the street index,
street guide or street file. No information about specific voters is included. An address-to-precinct lookup
uses these columns: `HouseNumLo`, `HouseNumHi`, `PreDir`, `StreetName`, `StreetSuffix`, `PostDir`, `Zip` and `PrecinctID`.

A row for 701 Laurel St, Menlo Park, would read:

| HouseNumLo | HouseNumHi | PreDir | StreetName | StreetSuffix | PostDir | Zip | PrecinctID |
|---|---|---|---|---|---|---|---|
| 701 | 701 | | LAUREL | ST | | 94025 | 44013 |

[Street ranges](ranges) can be built from public GIS data, such as parcels or address points placed on the precinct
map, and for most counties, they already are. An address tied to a parcel number (APN) is public record, not personal
information. Importing the street data extract simply brings a lookup from about 99.9% to 100%, answering what public
GIS data misses: a brand-new home, a street where the precinct line runs between neighbors, or a large parcel
that a precinct line cuts through.

## Sharing street data

The staff time involved in processing a street data extract request is likely
a net loss, so several counties already post street data as a free download. Running the report after each redraw
and posting the file answers every request at once.

[Back](./)
