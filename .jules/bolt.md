## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-15 - [FCM Notification Optimization]
**Learning:** Sending FCM notifications individually while creating a new `httpx.AsyncClient` for each token introduced massive network overhead due to redundant TCP/TLS handshakes and $N$ HTTP requests. Using FCM's multicast feature (`registration_ids`) and a shared client reduces overhead from $N$ to $\lceil N/1000 \rceil$ requests.
**Action:** Reuse HTTP clients for multiple requests and leverage batching/multicast APIs whenever possible to minimize network latency and connection setup costs.
