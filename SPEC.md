# Spec: tip calculator

A command line tool. `tip.py AMOUNT PERCENT` prints the tip and the total with two decimals.

- Refuse a negative amount or percent with a clear message and exit code 2.
- A `--split N` option prints the share of each person. N is 1 or more.
- Version 2: every message about a wrong input names the input and says what is needed.

Left out: currencies, a web page, saving any data, network access.

Budget: 2 PRs and 7 days.
