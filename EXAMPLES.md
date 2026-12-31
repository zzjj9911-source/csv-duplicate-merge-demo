# Before / after examples (fictional data)

## Order notifications export
Same order notice listed 2–3 times with different email capitalization, stray spaces, and three phone formats.

| | rows |
|---|---|
| Messy input | 18 |
| Clean output | 9 |
| Duplicates merged | 8 |
| Broken rows flagged (not deleted) | 1 |

Example: `ORD-1001` ×3 (`Alice@Example.com` / `alice@example.com` / `ALICE@EXAMPLE.COM`) → 1 row, `occurrences_merged = 3`. Reproduce it: `python3 merge_demo.py messy.csv out.csv` and `diff out.csv clean.csv`.

## Customer list export
Same customer appearing with different email capitalization and phone formats.

| | rows |
|---|---|
| Messy input | 22 |
| Clean output | 14 |
| Duplicates merged | 7 |
| Broken rows flagged (not deleted) | 1 |

## Want a free sample on your own export?
Send ~20 rows (mask names if you like; keep emails as-is or hash both sides the same way, otherwise duplicates can't be matched) and get your own before/after numbers free before paying anything.

Disclosure: I sell this as a paid product and a paid service. Self-run offline kit ($19, your data never leaves your computer) — unlike this free single-sample demo script, the kit lets you choose the merge key (email, sku, or order_id,notification_type,email) and includes three sample files, three blank templates, and a copy-paste quickstart for Windows/macOS/Linux: https://contra.com/products/LrOOe0ny-csv-duplicate-merger-kit-customer-and-order-exports-offline
Done-for-you instead: one file up to 5,000 rows is $50 fixed, delivered within 24 hours of receiving the file and confirming the merge rule, payment in platform escrow released after you check it: https://contra.com/s/NgXRY7FW-same-customer-emailed-twice-i-merge-duplicates-free-preview
