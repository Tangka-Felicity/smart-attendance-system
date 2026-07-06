## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-20 - [Parallel Bcrypt Hashing in Bulk Operations]
**Learning:** Sequential password hashing (Bcrypt) in a loop is a significant CPU bottleneck that blocks the FastAPI event loop, especially in bulk endpoints like CSV imports. Parallelizing these operations using  and  allows the app to utilize multiple cores and remains responsive.
**Action:** For any endpoint processing multiple password hashes or other heavy CPU-bound synchronous tasks, always parallelize using . Use SQLAlchemy savepoints () within loops to ensure that individual row failures don't roll back the entire batch.

## 2025-05-20 - [Parallel Bcrypt Hashing in Bulk Operations]
**Learning:** Sequential password hashing (Bcrypt) in a loop is a significant CPU bottleneck that blocks the FastAPI event loop, especially in bulk endpoints like CSV imports. Parallelizing these operations using `asyncio.to_thread` and `asyncio.gather` allows the app to utilize multiple cores and remains responsive.
**Action:** For any endpoint processing multiple password hashes or other heavy CPU-bound synchronous tasks, always parallelize using `asyncio.to_thread`. Use SQLAlchemy savepoints (`db.begin_nested()`) within loops to ensure that individual row failures don't roll back the entire batch.
