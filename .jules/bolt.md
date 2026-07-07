## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-15 - [Correlated Scalar Subqueries for Aggregation]
**Learning:** Using `JOIN` and `GROUP BY` across multiple one-to-many relationships (e.g., `Course` to `Enrollments` and `Sessions`) causes a Cartesian product that inflates count values. Correlated scalar subqueries (`.scalar_subquery().correlate(Table)`) avoid this bug and often perform better for list views.
**Action:** Use correlated scalar subqueries when aggregating counts or averages from multiple related tables in a single list query.

## 2025-05-15 - [N+1 Query Elimination in Lists]
**Learning:** Calculating values (like attendance percentage) in a Python loop for each item in a list result set creates an N+1 query bottleneck. This can be flattened into O(1) database queries using scalar subqueries in the initial `select`.
**Action:** Identify loop-based database calls in list endpoints and refactor them into the primary query.
