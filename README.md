# Same customer emailed twice? Merge duplicates by rule, not by exact match

> Free offline duplicate checker (runs in your browser, no upload): https://zzjj9911-source.github.io/csv-duplicate-merge-demo/
> Run it on your own file offline — CSV Duplicate Merger Kit, $19: https://contra.com/products/LrOOe0ny-csv-duplicate-merger-kit-customer-and-order-exports-offline

Export files often list the same notification 2–3 times: different email capitalization, stray spaces, three phone formats. Exact-match dedupe misses all of it, so customers get the same "shipped" / "payment failed" notice twice.

This repo is a reproducible demo on fictional data:

| | rows |
|---|---|
| Messy input | 18 |
| Clean output | 9 |
| Duplicates merged | 8 |
| Broken rows flagged (not deleted) | 1 |

Example: `ORD-1001` appeared 3 times (`Alice@Example.com` / `alice@example.com` / `ALICE@EXAMPLE.COM`) and merged into 1 row with `occurrences_merged = 3`.

## The merge rule
1. Normalize first: lowercase emails, trim spaces, strip phone formatting.
2. Merge on a composite key (order + type + email), not on the whole row.
3. Keep the latest status; count every merge.
4. Flag broken rows (e.g. missing email) instead of silently deleting them.

## Run it
```bash
python3 merge_demo.py messy.csv out.csv --summary summary.json
diff out.csv clean.csv   # no output = exact match
```

Files: `messy.csv` (fictional input), `clean.csv` (expected output), `merge_demo.py` (standard library only).

## Want this on your file?
Disclosure: I sell this as a paid product and a paid service. Self-run offline kit ($19, your data never leaves your computer) — unlike this free single-sample demo script, the kit lets you choose the merge key (email, sku, or order_id,notification_type,email) and includes three sample files, three blank templates, and a copy-paste quickstart for Windows/macOS/Linux: https://contra.com/products/LrOOe0ny-csv-duplicate-merger-kit-customer-and-order-exports-offline
Done-for-you instead: free preview on ~20 of your rows (mask names if you like; keep emails as-is or hash both sides the same way, otherwise duplicates can't be matched) before you pay anything; one file up to 5,000 rows is $50 fixed, delivered within 24 hours of receiving the file and confirming the merge rule, payment in platform escrow released after you check it: https://contra.com/s/NgXRY7FW-same-customer-emailed-twice-i-merge-duplicates-free-preview

## Related tools

- Free offline CSV duplicate checker (runs in your browser, no upload): https://zzjj9911-source.github.io/csv-duplicate-merge-demo/
- Small Business Tracker Bundle — bookkeeping, inventory, orders, pricing & invoices in one offline Excel workbook, $19: https://contra.com/products/gH7O9MYJ-small-business-tracker-bundle-bookkeeping-and-inventory-excel

Disclosure: I sell the paid products linked from this repo.
