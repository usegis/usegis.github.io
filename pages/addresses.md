# Address data

Under the California Public Records Act, the GIS data a county keeps,
such as its parcel map, is a public record, and the county must provide it
on request and cannot require licensing fees or impose distribution
restrictions. A precinct lookup matches house numbers to a precinct
by turning address data into [street ranges](ranges).
Address data comes four ways.

## 1. Master street index

The preferred option: each address or street range with its precinct, from Elections. See
[master street index](street-index).

**Method:** Each address keeps the county's own precinct.

**Result:** The most accurate answer, for every address the election system knows.

Publisher: Elections

## 2. Address points

Each address point marks one address at its location, with its house number,
street and zipcode.

**Method:** Each point is placed on the [precinct map](precincts), then the points are grouped into street ranges.

**Result:** The answers are right wherever the precinct map is current.

**With a precinct on each point:** The answers are the county's own, as in Inyo, San Benito and Trinity. Add a precinct
column to the layer the county already publishes, filled in with a spatial join to the current
[precinct map](precincts), and run the join again after each redraw.

![An example table of addresses with a new precinct column, filled in from a precinct map stacked over the address points](/precinct-column.svg)

Publisher: GIS, Planning, Public Works or 911 addressing

## 3. Parcels

Each parcel shape comes with its site address.

**Method:** Each parcel's center becomes an address point, which is placed on the [precinct map](precincts) and
grouped into street ranges.

**Result:** The answers are nearly as good as address points, but homes with no site address on file are missing.

Publisher: Assessor, GIS, IT or Public Works

## 4. Census ranges

Census TIGER gives ranges of possible house numbers on each side of each block.

**Method:** Each side is placed on the precinct map.

**Result:** The ranges work in towns but are often missing or wrong for rural addresses.

Publisher: Census TIGER (only where a county publishes no addresses)

## What a lookup reads

Only the address and its location. An address point or a parcel's site address needs no more than this:

| APN | SITUS_ADDR | SITUS_CITY | ZIPCODE |
|---|---|---|---|
| 062390600 | 601-701 Laurel St | Menlo Park | 94025 |

## Why publish it

Most counties already keep parcels or address points for their own work, and sharing them as a public layer is often
just a setting. With the county's own addresses, a lookup no longer guesses from Census ranges, and no one has to
scrape a map viewer or reach for confidential voter data.

[back](./)
