## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2026-06-27 - [FCM Push Notification Batching]
**Learning:** Instantiating `httpx.AsyncClient` inside a loop for each notification and sending individual requests is extremely inefficient due to repeated TCP handshake overhead and network latency. Using FCM's multicast feature (`registration_ids`) and reusing a single client reduces execution time from O(N) to O(N/1000).
**Action:** Always use multicast/batching and connection pooling (reusing a client) for external API calls in loops.
