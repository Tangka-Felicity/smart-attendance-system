## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-20 - [Course Listing Optimization with Scalar Subqueries]
**Learning:** Using multiple JOINs with GROUP BY on independent one-to-many relationships (like Enrollments and Sessions) in SQLAlchemy caused a Cartesian product bug, inflating counts (e.g., total_students and total_sessions). Additionally, calculating attendance in a loop created an N+1 query bottleneck.
**Action:** Replace join-based counts with correlated scalar subqueries to ensure correctness and move per-item calculations (like averages) into the main query to reduce database round-trips from O(N) to O(1).
