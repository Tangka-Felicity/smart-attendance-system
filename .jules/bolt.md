## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-15 - [Correlated Scalar Subqueries for Accurate Aggregation]
**Learning:** Using multiple `JOIN`s combined with `GROUP BY` to aggregate counts from different one-to-many relationships (e.g., students and sessions for a course) results in a Cartesian product fan-out, causing inflated and incorrect counts. Moving these aggregations to correlated scalar subqueries ensure accuracy by isolating each count and eliminates N+1 query bottlenecks.
**Action:** Use correlated scalar subqueries (`.scalar_subquery().correlate(Table)`) when aggregating from multiple unrelated or distinct one-to-many relationships in a single list endpoint.
