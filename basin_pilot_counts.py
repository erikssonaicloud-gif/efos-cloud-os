"""Recalculate the restricted legal basin pilot from its editable workbook.
Run: python basin_pilot_counts.py [Basin_Pilot_Evidence.xlsx]
Requires openpyxl. Counts describe related handoffs, not independent cases.
"""
from collections import Counter
from pathlib import Path
import sys

from openpyxl import load_workbook


def records(sheet):
    rows = sheet.values
    columns = next(rows)
    return [dict(zip(columns, row)) for row in rows if any(row)]


def summarize(path):
    book = load_workbook(path, read_only=True, data_only=True)
    documents = records(book["Documents"])
    handoffs = records(book["Handoffs"])
    reviews = records(book["Reviews"])
    ids = {row["ID"] for row in documents}
    assert len(ids) == len(documents), "Duplicate document ID"
    assert len({r["ID"] for r in handoffs}) == len(handoffs), "Duplicate handoff ID"
    assert len({r["ID"] for r in reviews}) == len(reviews), "Duplicate review ID"
    for row in handoffs:
        assert {row["From"], row["To"]} <= ids, row["ID"]
        assert row["Locator"] and row["Evidence"], row["ID"]
    for row in reviews:
        assert row["Document"] in ids, row["ID"]
    for row in records(book["Exclusions and gaps"]):
        assert not row["Document"] or row["Document"] in ids
    totals = Counter((r["Case"], r["Test"], r["Result"]) for r in handoffs)
    for (case, test, result), n in sorted(totals.items()):
        denominator = sum(v for (c, t, _), v in totals.items() if (c, t) == (case, test))
        print(f"{case} | {test} | {result}: {n}/{denominator}")
    print(f"{len(documents)} documentary units; {len(handoffs)} handoffs; {len(reviews)} review events")
    book.close()


if __name__ == "__main__":
    default = Path(__file__).with_name("Basin_Pilot_Evidence.xlsx")
    summarize(Path(sys.argv[1]) if len(sys.argv) > 1 else default)
