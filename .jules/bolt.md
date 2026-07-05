## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-15 - [Subquery Optimization for Aggregates]
**Learning:** Using multiple JOINs on one-to-many relationships (e.g., students and sessions for a course) results in a Cartesian product that incorrectly inflates aggregate counts (func.count). Additionally, calculating related data in a loop causes an N+1 query bottleneck. Replacing these with correlated scalar subqueries ensure correct results and significantly improves performance.
**Action:** Use correlated scalar subqueries for counts and averages in list endpoints to avoid data fan-out and reduce database round-trips.
