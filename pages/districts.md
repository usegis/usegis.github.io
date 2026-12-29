# District list

A district list is a county's own list of precincts, each with the districts it's in, from Congress down to school, fire
and water. With one, a precinct lookup becomes a "find my district" page: type an address, and see every district it's in
and who holds each office.

This is for a county that wants the page on its own website. A lookup that only finds a precinct doesn't need it. State
and federal districts are on public maps, but often only the county has the whole list of local ones.

**Elections Office:** Export one report from the election system, a list of precincts with their districts.

- **DFM:** the "District Precinct File" report, `PDMJ001`
- **DIMS:** the "Precincts Within Districts" report, `200.02`

**GIS or Planning:** Add a column for each kind of district to the [precinct map](precincts) the county already publishes.
Where each kind of district has its own map, a spatial join can fill in the columns. Check the precincts along the
edges.

**Best file format:** A CSV, text or Excel export, or a live layer. A lookup uses the precinct and the district, under any
column names, with the same precinct numbers as the precinct map:

```
PRECINCT_ID,DISTRICT
44013,16th Congressional District
44013,4th Supervisorial District
44013,Menlo Park City School District
```

**What a resident sees:** Here are some of the districts for 701 Laurel St, Menlo Park, in San Mateo County's precinct 44013:

| Office | District |
| --- | --- |
| United States Congress | 16th Congressional District |
| County supervisor | 4th Supervisorial District |
| City council | Menlo Park City Council District 3 |
| School district | Menlo Park City School District |
| Fire district | Menlo Park Fire Protection District |

**What the county adds:** The name of the person in each office, a link to their official page, and the dates their term
starts and ends. This part is done by hand. The page shows only who holds each office, never candidates or endorsements.

**Keeping it current:** Export the list again when district or precinct lines change, and update the names when new terms
begin. [Keeping it current](updates) covers the rest.

**Accuracy starts with the address:** The page can only show the right districts if it finds the right precinct, so an
[attributed list](attributed) comes first.

## For developers

The list becomes one small file for the county. Each district is named once, and each precinct lists its districts:

```
{
  "names": {
    "CD-16": ["United States Congress", "16th Congressional District"],
    "CO-4": ["Supervisorial district", "4th Supervisorial District"]
  },
  "precincts": {
    "44013": ["CD-16", "CO-4"]
  }
}
```

[Back](./)
