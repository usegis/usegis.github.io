# Keeping it current

Precinct lines can change at any time, but what matters is that the data is right in the months before each primary
and general election. Each way of sharing it stays current differently.

- **[Precinct map](precincts):** a live layer is current once it's updated after each redraw. Otherwise the Statewide
  Database's copy stands in, months after each election.
- **[Master street index](street-index):** Monterey and San Francisco post the file. Each file is dated, so it's clear when
  it's out of date: run the report and post a new one after each redraw.
- **[Address points](addresses#address-points) with precincts:** Inyo, San Benito and Trinity keep each address's precinct
  on their address layer. A live layer looks current whether it is or not, so the join has to be run again after each redraw, by
  whoever keeps the layer, not only the person who set it up.

The two work best together: load the master street index from Elections onto the address layer after each redraw.

[back](./)
