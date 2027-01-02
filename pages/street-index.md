# Street index

A street index is a county's own list of addresses or street ranges, each with its precinct. The state calls it the
"Master street index (address-to-precinct-assignment file)". Our precinct lookup uses [street ranges](ranges) that start
from public Census data, and a street index makes them more accurate, in counties big and small.

The street index is never republished. It is only used to adjust where a precinct starts or ends along a street, or to
add a street missing from Census data.

## What a street index solves

Without a street index, a lookup places [address points or parcels](addresses) on the precinct map. That works well
in town, but rural addresses are harder:

- A home can sit far back from its road, across a precinct line from the road itself.
- One road can go by several names, and the address points may use a different one.
- The middle of a large parcel can fall in the next precinct.

A street index gives the county's own answer for each address.

## Where it comes from

The Elections Office exports one report from its election system:

- **DFM:** the "Street Extract" report, `SGMJ001`
- **DIMS:** the "Street Detail Full" report, `300.11`
- **ProVista:** each address with its precinct

Some counties post this list as a free download, while others send it on request with no fee. Fortunately, some counties
that treat this as a California Public Records Act (CPRA) request don't charge a fee, since it is an existing digital
report. The UseGIS policy is to only use free public data.

## Preferred format

A CSV, text or Excel export is best, and any other file works too. A lookup uses the site address, zip code
and precinct, under any column names:

```
SITUS_ADDR,ZIPCODE,PRECINCT_ID
701 Laurel St,94025,44013
```

## Simplified format

An `SGMJ001` street extract lists every address in the county, so the file can be big and hard to send for a large
county. Instead of passing on a handling fee, a county can use the [convert tool](/convert/) to turn the extract into a
short list of street ranges, around one hundred times smaller. Everything runs on your computer, and nothing is
uploaded.

Some counties also keep each address's precinct on their [address points](addresses#address-points).

[back](./)
