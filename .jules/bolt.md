## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-15 - [Notification Count Optimization]
**Learning:** The `list_notifications` endpoint was fetching all unread notification objects just to count them in Python. This was a major efficiency leak as the number of notifications grows. Replacing `len(res.scalars().all())` with `func.count()` at the database level achieved a ~10.75x speedup in benchmarks (0.0659s down to 0.0061s for 5000 records).
**Action:** Use `select(func.count()).select_from(Table)` for any "total" or "unread" counts to keep data transfer at O(1) regardless of table size.
