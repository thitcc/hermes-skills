# Online return window

This fictional policy applies to online orders and retries, not in-store exchanges or payment disputes. The day of purchase is day zero. Negative elapsed days are invalid.

| Approved decision | Original purchase date | Last eligible day, inclusive |
| --- | --- | ---: |
| DEV-07 · Operations, record 7 | Before 2026-06-01 | 10 |
| DEV-11 · Operations, record 11 | On or after 2026-06-01 | 14 |

DEV-11 allows more time for remote pickups. A retry honors the terms in effect at purchase. DEV-15 proposes 21 days but is **not approved**.

The caller supplies a valid, zero-padded ISO calendar date (`YYYY-MM-DD`) and calculates elapsed days. See the [boundary tests](../../billing/window_test.go) and the [retry test](../../jobs/retry_test.go).
