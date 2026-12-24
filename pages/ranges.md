# Street ranges

Street ranges turn an address into a precinct with small static files: no database, no server and no geocoder. They're
safe to host, as there is no database to break into and no server to maintain, so a county can put the files on the
website it already has. The lookup runs in the browser. It opens the file for one zipcode and finds the street there, so
the address someone types never leaves their device.

## A simple format

Each zipcode has one file. It lists each street, with ranges of house numbers and the precinct they're in. A range covers
one side of the street, so its numbers are all odd or all even. Here is part of `counties/41/streets/94025.json`, for
zipcode 94025 in San Mateo County, which is number 41:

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

To look up 701 Laurel St, find `LAUREL ST` and take the odd range that includes 701, from 401 to 999. The precinct is
44013, after the county's 41.

The files stay simple because the [precinct-lookup](https://www.npmjs.com/package/precinct-lookup) library does the extra
work. It reads an address the way people type it, such as `Laurel Street` for `Laurel St`, with a unit number, or with
the direction before or after the name, and finds the right street. That's why no geocoder is needed.

All of California is about 1.6 million ranges in about 2,070 files, 12 MB compressed.

## Where the ranges come from

Census TIGER, which is public, lists the possible house numbers on each block. Those numbers fill out the ranges, so a
range shows what's possible, not which homes exist: there may be no 401 or 999 on Laurel St. A home built there tomorrow
already has an answer.

County data makes the ranges accurate:

- The [precinct map](precincts) says which precinct each range is in.
- [Address points](addresses) or a [street extract](attributed) show where along a street the precinct changes, and add
  streets and numbers that Census is missing.

Only the finished ranges are published, never the street extract a county sends.

## From an election system

Election systems already keep street ranges, and can write them out as one small spreadsheet with nothing about voters
in it. A county that shares this file gets a lookup that gives its own answer for every address. It's a CSV file with
eight columns, one row for each run of house numbers on one side of a street in one precinct:

```
Street,Type,Direction,Zip,From,To,Side,Precinct
LAUREL,ST,--,94025,701,799,O,44013
```

| Column | What it holds |
| --- | --- |
| `Street` | The street's name, without its type or direction |
| `Type` | Its type, as `ST`, `AVE` or `RD`, or blank |
| `Direction` | `N--` for N Main St, `--W` for Civic Center Dr W, or `--` |
| `Zip` | The five-digit zip code |
| `From`, `To` | The first and last house numbers in the run |
| `Side` | `O` for odd numbers, `E` for even, `B` for both |
| `Precinct` | The precinct number |

An address on a precinct line can appear twice, once for each precinct, and the lookup says it may be in either.

- **DIMS:** The Street Detail Full report (300.11) has all eight columns, so a CSV or Excel copy works as it is.
- **DFM's EIMS:** The Street Extract (`SGMJ001`) lists every address with its precinct, plus many columns a lookup
  doesn't use. Open [usegis.org/convert](https://usegis.org/convert) and choose the extract to turn it into this file,
  leaving every other column out. It runs in the browser, so the extract stays on your own computer. With Node.js,
  `npx sgmj001-to-dims SGMJ001_StreetExtract.TXT` does the same.
- **Any other system:** A street guide or street index report with the same columns works, in any order and with other
  names.

## Outlines and districts

A second file for each zipcode, `counties/41/shapes/94025.json`, holds the outline of each precinct, to show it on a map.
A [district list](districts), one file for the county, adds the districts each precinct is in.

[Back](./)
