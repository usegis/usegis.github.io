# Lookup tools

With all required information available as public data, an address-to-precinct lookup is easy and advantageous with
[street ranges](ranges). It needs no database, server or geocoder. Only static files need to be published, and a typed
address never leaves the browser. The [sample app](https://lookup.usegis.org/) and the associated
[open source library](https://www.npmjs.com/package/precinct-lookup) both read them.

## From an address to its districts

Take 701 Laurel St, Menlo Park, in zipcode 94025:

1. The lookup opens the street ranges file for 94025 and finds `LAUREL ST`.
2. The run of odd numbers from 401 to 999 holds 701, and it's in precinct 44013.
3. The precinct's outline shows it on a map.
4. The [district list](districts) gives precinct 44013's districts: the 16th Congressional District, the 4th
   Supervisorial District, Menlo Park City Council District 3, the Menlo Park City School District and the rest.

## What goes into it

Street ranges are only as good as the county data behind them. The [precinct shapefiles](precincts) say where each
precinct's lines are and how current they are, and the [address data](addresses) says which house numbers are where.
Best of all is a [master street index](street-index), each address or street range with its precinct, from Elections.
The closer both are to the county's own records, the more voters get the right answer. [Keeping it current](updates) covers
when each needs updating.

For a county whose master street index is an SGMJ001 street extract, often too big to email, the
[convert tool](/convert/) turns the extract into a short list of street ranges. Everything runs in the browser, and
nothing is uploaded.

## Where UseGIS can help

A county's precinct map reaches the Statewide Database after every election, but a county may not know what's been
published from it, or how that compares with its own records. UseGIS can be the bridge. We gather what's already
public about a county, the Statewide Database's precinct map, Census street ranges and the county's own parcels or
address points, and hand back a starting point: a precinct map on the county's own lines or parcels, each piece
marked with where it came from, and a short list of the few places to check. The county corrects what it knows, and
the result is the county's to publish. Even an office without GIS staff can review a short list.

## Why publish it

Publishing once is less work than sending the same file to each requester after every redraw. A precinct map already
becomes public through the Statewide Database, just months late; posting the current one is only being early. Public
layers mean no one has to scrape a county's map viewer or reach for confidential voter data. And with a master street index, a
county can run accurate tools for its own residents, adding its own [district list](districts) if it likes.
