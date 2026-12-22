"""The price change log, stored as one CSV per calendar month (UTC).

A single append-only file outgrew GitHub's 100 MB per-file limit, and from
then on every push was rejected. Monthly files keep each one far below it.

    data/history/price_changes/YYYY-MM.csv

Every file has the same header. Read them in name order to get the whole log in
observed_at order.
"""
import csv, glob, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "data", "history", "price_changes")


def path_for(observed_at):
    """The file a row observed at this ISO-8601 UTC timestamp belongs in."""
    return os.path.join(DIR, f"{observed_at[:7]}.csv")


def files():
    return sorted(glob.glob(os.path.join(DIR, "[0-9][0-9][0-9][0-9]-[0-9][0-9].csv")))


def rows():
    """Every change row, oldest file first."""
    for path in files():
        with open(path, newline="") as f:
            yield from csv.DictReader(f)


def append(observed_at, fields, changes):
    path = path_for(observed_at)
    new_file = not os.path.exists(path)
    os.makedirs(DIR, exist_ok=True)
    with open(path, "a", newline="") as f:
        w = csv.DictWriter(f, fields)
        if new_file:
            w.writeheader()
        for c in changes:
            w.writerow(c)
    return path
