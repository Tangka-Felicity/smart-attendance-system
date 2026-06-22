## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-15 - [Cartesian Product and N+1 in Course Listings]
**Learning:** Combining multiple one-to-many relationships (like Course -> Enrollments and Course -> Sessions) in a single query with `JOIN` and `func.count` causes a Cartesian product fan-out, resulting in incorrectly inflated counts. Additionally, fetching related metrics (like attendance) in a loop creates an N+1 query problem.
**Action:** Use correlated scalar subqueries (`.correlate(Table).scalar_subquery()`) to perform independent aggregations within the main query. This fixes the Cartesian product bug, eliminates N+1 queries, and maintains O(N) database performance.
