# FAQ

## Why did exact-match dedupe miss my duplicates?
Because the rows are not exact copies: email capitalization, stray spaces, and phone formats differ. Normalize first, then merge on a composite key (order + type + email). Fictional demo: 18 rows in, 9 clean rows out, 8 duplicates merged, 1 broken row flagged.

## What happens to broken rows?
They are flagged and counted, never silently deleted, so you can decide what to do with them.

## How does the free preview work?
Send ~20 rows: mask names if you like; keep emails as-is or hash both sides the same way, otherwise duplicates can't be matched. You see exactly what would merge and what would be flagged before paying anything.

## What does the full cleanup cost?
$50 fixed for one file up to 5,000 rows, delivered within 24 hours of receiving the file and confirming the merge rule. Payment stays in platform escrow and is released after you check the clean file. Larger or messier files are quoted upfront.

## Can I just run it myself?
Yes — the offline CSV Duplicate Merger Kit is $19, runs on your computer, and your data is never uploaded. Unlike this free single-sample demo script, the kit lets you choose the merge key (email, sku, or order_id,notification_type,email) and includes three sample files, three blank templates, and a copy-paste quickstart for Windows/macOS/Linux: https://contra.com/products/LrOOe0ny-csv-duplicate-merger-kit-customer-and-order-exports-offline

Disclosure: this is a paid product and a paid service. Done-for-you service: https://contra.com/s/NgXRY7FW-same-customer-emailed-twice-i-merge-duplicates-free-preview
