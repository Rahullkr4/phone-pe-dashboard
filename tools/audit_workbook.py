"""Read-only audit of a transaction-level Excel workbook.

Prints aggregate counts only; does not export user IDs or modify the source.
"""
import argparse
import json
from collections import Counter
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

from openpyxl import load_workbook


def normalize(value):
    return str(value).strip() if value is not None else ""


def audit(path, sheet, transaction, user, amount, status, tx_date, success=("success", "successful", "successfull")):
    book = load_workbook(path, read_only=True, data_only=True)
    try:
        ws = book[sheet]
        rows = ws.iter_rows(values_only=True)
        headers = [normalize(v) for v in next(rows, ())]
        fields = [transaction, user, amount, status, tx_date]
        if any(headers.count(field) != 1 for field in fields):
            raise ValueError("Each selected column must exist exactly once in the header row: " + repr(headers))
        idx = [headers.index(field) for field in fields]
        if len(set(idx)) != len(idx):
            raise ValueError("Select a different column for every required field.")
        success = {s.strip().casefold() for s in success}
        ids, users, statuses, monthly = set(), set(), Counter(), Counter()
        missing = Counter()
        total = Decimal(0)
        n = duplicate = invalid_amount = negative_amount = invalid_date = successful = valid_amount = 0
        for row in rows:
            if not any(v is not None and v != "" for v in row):
                continue
            tid, uid, money, state, dt = (row[i] if i < len(row) else None for i in idx)
            n += 1
            tid, uid, state = normalize(tid), normalize(uid), normalize(state).casefold()
            if not tid:
                missing["transaction_id"] += 1
            elif tid in ids:
                duplicate += 1
            else:
                ids.add(tid)
            if uid:
                users.add(uid)
            else:
                missing["user_id"] += 1
            if state:
                statuses[state] += 1
                successful += state in success
            else:
                missing["status"] += 1
            if money is None or normalize(money) == "":
                missing["amount"] += 1
            else:
                try:
                    val = Decimal(normalize(money))
                    if not val.is_finite():
                        raise InvalidOperation
                    valid_amount += 1
                    total += val
                    negative_amount += val < 0
                except (InvalidOperation, ValueError):
                    invalid_amount += 1
            if dt is None or normalize(dt) == "":
                missing["date"] += 1
            else:
                try:
                    day = dt if isinstance(dt, date) else datetime.fromisoformat(normalize(dt))
                    monthly[day.strftime("%Y-%m")] += 1
                except (ValueError, TypeError):
                    invalid_date += 1
        return {
            "sheet": sheet, "nonempty_rows": n,
            "distinct_nonblank_transaction_ids": len(ids), "duplicate_transaction_id_rows": duplicate,
            "distinct_nonblank_user_ids": len(users), "status_counts": dict(sorted(statuses.items())),
            "successful_rows": successful, "successful_row_rate": round(successful / n, 6) if n else None,
            "sum_valid_amounts_all_statuses": str(total), "valid_amount_rows": valid_amount,
            "invalid_amount_rows": invalid_amount, "negative_amount_rows": negative_amount,
            "missing_fields": {key: missing[key] for key in ("transaction_id", "user_id", "status", "amount", "date")},
            "invalid_date_rows": invalid_date, "monthly_row_counts": dict(sorted(monthly.items())),
            "note": "Row-level totals; resolve duplicate IDs before equating rows with transactions. Success rate uses all nonempty rows, including blank statuses. Amount total includes every status."
        }
    finally:
        book.close()


def inspect(path):
    book = load_workbook(path, read_only=True, data_only=True)
    try:
        return [{"sheet": ws.title, "header": [normalize(v) for v in next(ws.iter_rows(values_only=True), ())]} for ws in book.worksheets]
    finally:
        book.close()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("workbook", type=Path)
    p.add_argument("--inspect", action="store_true", help="List sheet names and first-row headers only.")
    for arg in ("sheet", "transaction-id", "user-id", "amount", "status", "date"):
        p.add_argument("--" + arg)
    p.add_argument("--success", action="append", help="Successful status spelling; repeat to allow multiple labels.")
    args = p.parse_args()
    if not args.workbook.is_file():
        p.error(f"Workbook not found: {args.workbook}. Download the XLSX linked in Dataset.")
    if args.inspect:
        report = inspect(args.workbook)
    else:
        fields = (args.sheet, args.transaction_id, args.user_id, args.amount, args.status, args.date)
        if not all(fields):
            p.error("Use --inspect first, then provide --sheet and all five exact headers.")
        try:
            report = audit(args.workbook, *fields, **({"success": args.success} if args.success else {}))
        except (ValueError, KeyError) as exc:
            p.error(str(exc))
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
