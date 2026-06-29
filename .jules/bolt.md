## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-22 - [Parallelizing CPU-bound Tasks in FastAPI]
**Learning:** Bcrypt password hashing is a significant CPU bottleneck when called sequentially in a loop. Since bcrypt often releases the Python Global Interpreter Lock (GIL), offloading it to a thread pool via `run_in_executor` and using `asyncio.gather` allows for substantial speedups without blocking the event loop.
**Action:** Use `run_in_executor` to parallelize CPU-intensive operations like hashing during bulk imports or intensive processing.

## 2025-05-22 - [Batched Database Operations]
**Learning:** Frequent calls to `await db.flush()` in a loop create unnecessary network roundtrips and transaction overhead. Combining multiple object additions (e.g., a User and its dependent Student) into a single flush reduces I/O latency.
**Action:** Minimize the number of database flushes by adding multiple objects to the session and flushing them together when logical consistency allows.
