## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-15 - [Correlated Scalar Subqueries vs Joins for Aggregates]
**Learning:** Joining multiple one-to-many relationships (e.g., Course to Enrollments AND Sessions) in a single query with `GROUP BY` and `COUNT` causes a Cartesian product fan-out, resulting in inflated and incorrect counts. Additionally, calculating related data (like attendance averages) in a loop introduces an N+1 query problem.
**Action:** Use correlated scalar subqueries (with `.correlate(ParentTable)`) to calculate counts and averages for related entities in list endpoints. This ensures correct results, eliminates N+1 queries, and typically provides a 2x-5x performance boost.
