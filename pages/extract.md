# Street guide

An elections office's street guide matches each address with its precinct. It's a report from the election system, with
no names or voter records. Some systems call it the street data extract, street file or street detail.

## Which report to run

| Election system | Report |
| --- | --- |
| DFM (EIMS) | Street Extract, `SGMJ001` |
| DIMS | Street Detail Full, 300.11 |
| Any other | The list of addresses or street ranges, each with its precinct |

One row for each address and one row for each street range work equally well.

## What to send

Any format works. If it's just as easy, a CSV, text or Excel export is ideal, because columns a lookup doesn't need,
such as the number of voters, can be removed before sending. A PDF is fine too.

An address-to-precinct lookup uses only the house numbers, street, zipcode and precinct:

```
HouseNumLo,HouseNumHi,PreDir,StreetName,StreetSuffix,PostDir,Zip,PrecinctID
701,701,,LAUREL,ST,,94025,44013
```

Column names differ from one system to the next, so there's no need to rename them. Where a range covers one side of the
street, the side (odd, even or both) helps too.

## What it adds

[Street ranges](ranges) can be built from public GIS data, such as parcels or address points placed on the precinct map,
and for most counties, they already are. An address tied to a parcel number (APN) is public record, not personal
information. In the counties checked so far, public data alone gives the county's own precinct for 91 to 99 of every 100
addresses, and most of the rest get no answer rather than a wrong one. The street guide settles those: a brand-new home,
a street where the precinct line runs between neighbors, or a large parcel that a precinct line cuts through.

## How a lookup uses it

Each address on the county's list gets the county's precinct. Public data, such as Census address ranges and the
county's parcels or address points, fills in what the list leaves out, like businesses. The guide itself is never
posted; only the street ranges built from it are.

## Sharing accurate data

Processing each request takes staff time, so some counties post their street guide as a free download. Running the
report after each redraw and posting the file answers every request at once. [Keeping it current](updates) covers when
to post a new one.

[Back](./)
