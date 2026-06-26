## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2026-06-26 - [Course List Cartesian Product Optimization]
**Learning:** Joining multiple one-to-many relationships (e.g., Course with Enrollments and Sessions) in a single query created a Cartesian product, leading to incorrect multiplied counts and poor performance. Using correlated scalar subqueries decoupled these calculations, fixing the logic and improving query speed.
**Action:** When aggregating counts or averages from multiple related tables in a list endpoint, use correlated scalar subqueries instead of JOIN + GROUP BY to avoid Cartesian products and maintain O(N) performance.
