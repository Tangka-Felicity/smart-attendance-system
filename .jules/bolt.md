## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-15 - [SQLAlchemy Cartesian Product Overcounting Fix]
**Learning:** Joining multiple one-to-many relationships (e.g., Course to Enrollments and Course to Sessions) in a single SQLAlchemy query with `group_by` causes a Cartesian product, leading to incorrectly inflated counts.
**Action:** Use correlated scalar subqueries (`scalar_subquery().correlate(ParentTable)`) to calculate counts and averages for related entities independently. This ensures data correctness and avoids the N+1 query bottleneck by performing all calculations in a single database round-trip.
