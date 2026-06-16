## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2026-06-16 - [Scalar Subquery Optimization for Listings]
**Learning:** Listing endpoints that join multiple one-to-many relationships (e.g., Students and Sessions for a Course) suffer from two issues: 1) row multiplication leading to incorrect aggregate counts (overcounting), and 2) N+1 query bottlenecks if aggregates are calculated in a loop. Moving these to scalar subqueries with `.correlate(Table)` reduces the query count to O(1) and ensures accurate counts without the overhead of `GROUP BY` and `DISTINCT`.
**Action:** Use scalar subqueries for aggregate counts and averages in listing endpoints to avoid N+1 queries and join-based overcounting. Always use `.correlate()` to ensure proper correlation with the outer query.
