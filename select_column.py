import csv
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python select_column.py COLUMN")
        return 1
    try:
        rows = list(csv.reader(sys.stdin, strict=True))
        if not rows or len(set(rows[0])) != len(rows[0]):
            raise ValueError
        header = rows[0]
        if sys.argv[1] not in header or any(len(row) != len(header) for row in rows):
            raise ValueError
        index = header.index(sys.argv[1])
    except (ValueError, csv.Error):
        print("Invalid CSV or column")
        return 1
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerows([row[index]] for row in rows)
    return 0

if __name__ == "__main__":
    sys.exit(main())
