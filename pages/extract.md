# Street guide

An elections office's street guide matches each address with its precinct, so a lookup can give the county's own answer.
It's a report from the election system, also called the street data extract, street file or street detail. What to send:

- DFM (EIMS): Street Extract, `SGMJ001`
- DIMS: Street Detail Full, 300.11

On any other system, extract a list of addresses or street ranges, each with its precinct. One row for each address and
one row for each street range work equally well.

## File format

Any format works, and a CSV, text or Excel export is ideal. A lookup uses the house numbers, street, zipcode and
precinct, under any column names:

```
HouseNumLo,HouseNumHi,PreDir,StreetName,StreetSuffix,PostDir,Zip,PrecinctID
701,701,,LAUREL,ST,,94025,44013
```

If the report lists street ranges, the lookup also uses the side of the street: odd, even or both.

Posting the file after each redraw answers every request at once. [Keeping it current](updates) covers when to post a
new one.

[Back](./)
