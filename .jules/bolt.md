## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-15 - [HTTP Client Pooling & Batching]
**Learning:** Creating a new `httpx.AsyncClient` for every external request (FCM, Face++) adds significant overhead due to redundant TCP/TLS handshakes. Shared client pooling can improve concurrent request performance by ~74%. Additionally, batching multiple individual requests into a single multicast request (e.g., in FCM) dramatically reduces network round-trips.
**Action:** Use a centralized `httpx.AsyncClient` integrated into the application lifespan for all external service calls. Implement batching/multicast for notification services when sending to multiple recipients.
