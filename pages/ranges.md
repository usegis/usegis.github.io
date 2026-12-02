# Street ranges

A precinct lookup doesn't need a database, a server or a geocoder. Everything it needs fits in small static files,
one for each zipcode, that any web host can serve and any browser can read.

## One file for each zipcode

The file lists each street in the zipcode, with runs of house numbers and the precinct they're in. A run covers one side of the
street, so both ends are odd or both are even. Here is part of `counties/41/streets/94025.json`, where 41 is San Mateo County
and 94025 the zipcode:

```
{
  "LAUREL ST": [
    [300, 998, "4144013"],
    [401, 999, "4144013"],
    [1000, 1198, "4144033"],
    [1001, 1399, "4144014"]
  ],
  "MERRILL ST": [
    [1000, 1198, "4144014"],
    [1001, 1199, "4144014"]
  ]
}
```

To look up 701 Laurel St in 94025: open `counties/41/streets/94025.json`, find `LAUREL ST`, and take the run that
includes 701 on the odd side, 401 to 999. The answer is precinct 44013 (the first two digits, 41, are the county's
folder).

A run covers every house number that could be on that stretch, not only the ones there today: there may be no 401 or
999 on Laurel St, and that doesn't matter. The ranges map what's possible, so a home built tomorrow already gets an
answer.

## How they're made

The [address data](addresses) is placed on the [precinct map](precincts). House numbers next to each other on the same
side of a street, in the same precinct, become one run. Where the county has no address for a stretch, Census TIGER's
ranges fill in. Census's ranges aren't perfect: on a short court in Menlo Park numbered 100 to 499, Census also lists
1900 to 1998 on one side. No home has those numbers, so no one entering a real address gets a wrong answer; a range only
matters where someone lives. Street names are written one way everywhere (`LAUREL ST`, never `Laurel Street`), and the lookup reads
a typed address the same way.

## Outlines

A second small file for each zipcode, `counties/41/shapes/94025.json`, holds the outline of each precinct in it, so the lookup can show the precinct on a
map. The [district list](districts), one file for the county, adds the districts each precinct is in.

## Small enough to copy

Every street range in California is about 1.6 million runs in 2,059 zipcode files, about 12 MB compressed. A county's
files can sit on its own website, next to its own lookup page, with no server to run.

[Back](./)
