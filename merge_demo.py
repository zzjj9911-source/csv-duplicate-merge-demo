#!/usr/bin/env python3
"""Deduplicate messy customer notification / order exports.

Merges repeated notifications for the same order + type + email
(case/whitespace-insensitive), keeps the latest status/message,
normalizes email/phone/order_id, and writes a clean CSV + JSON summary.
Standard library only — runs anywhere with Python 3.
"""
import argparse
import csv
import json
import re
import sys
from collections import OrderedDict


def norm_email(v):
    return (v or "").strip().lower()


def norm_order(v):
    return (v or "").strip().upper()


def norm_type(v):
    return (v or "").strip().lower()


def norm_phone(v):
    digits = re.sub(r"\D", "", v or "")
    if len(digits) == 11 and digits.startswith("1"):
        digits = digits[1:]
    if len(digits) == 10:
        return f"+1{digits}"
    return digits


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", help="messy input CSV")
    ap.add_argument("output", help="clean output CSV")
    ap.add_argument("--summary", help="optional JSON summary path")
    args = ap.parse_args()

    groups = OrderedDict()
    total = 0
    invalid = 0

    with open(args.input, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for raw in reader:
            total += 1
            email = norm_email(raw.get("email"))
            order_id = norm_order(raw.get("order_id"))
            ntype = norm_type(raw.get("notification_type"))
            if not email or "@" not in email or not order_id or not ntype:
                invalid += 1
                continue
            key = (order_id, ntype, email)
            sent_at = (raw.get("sent_at") or "").strip()
            row = {
                "order_id": order_id,
                "customer_name": (raw.get("customer_name") or "").strip(),
                "email": email,
                "phone": norm_phone(raw.get("phone")),
                "notification_type": ntype,
                "message": (raw.get("message") or "").strip(),
                "status": (raw.get("status") or "").strip().lower(),
                "amount_usd": (raw.get("amount_usd") or "").strip(),
                "first_seen": sent_at,
                "last_seen": sent_at,
                "occurrences_merged": 1,
            }
            if key not in groups:
                groups[key] = row
            else:
                g = groups[key]
                g["occurrences_merged"] += 1
                if sent_at < g["first_seen"]:
                    g["first_seen"] = sent_at
                if sent_at >= g["last_seen"]:
                    # keep the freshest message/status
                    g["last_seen"] = sent_at
                    g["message"] = row["message"]
                    g["status"] = row["status"]
                    g["customer_name"] = row["customer_name"] or g["customer_name"]
                    g["phone"] = row["phone"] or g["phone"]
                    g["amount_usd"] = row["amount_usd"] or g["amount_usd"]

    rows = sorted(groups.values(), key=lambda r: (r["last_seen"], r["order_id"]))
    fields = [
        "order_id", "customer_name", "email", "phone", "notification_type",
        "message", "status", "amount_usd", "first_seen", "last_seen",
        "occurrences_merged",
    ]
    with open(args.output, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    valid = total - invalid
    summary = {
        "input_rows": total,
        "invalid_rows_excluded": invalid,
        "valid_rows": valid,
        "clean_rows": len(rows),
        "duplicate_notifications_merged": valid - len(rows),
        "reduction_pct": round(100 * (1 - len(rows) / total), 1) if total else 0,
    }
    if args.summary:
        with open(args.summary, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
