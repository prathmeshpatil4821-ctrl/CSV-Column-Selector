# CSV Column Selector

Read a small synthetic CSV table from standard input. Supply a case-sensitive header name; all headers must be unique and rows must have the same number of fields. The output is valid one-column CSV.

**How it works:** Locate the requested header index and write that indexed value for every record using Python's CSV parser.

Example input saved as `example.csv`:
```csv
part,count
A,3
B,5
```
```sh
python select_column.py count < example.csv
```
Expected:
```text
count
3
5
```
No external packages.
