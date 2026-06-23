## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-15 - [FCM Push Notification Batching]
**Learning:** Sending push notifications one-by-one by creating a new `httpx.AsyncClient` for each token is extremely inefficient due to repeated TCP/TLS handshakes and high network overhead. Reusing the client and utilizing FCM's legacy multicast feature (`registration_ids`) to batch up to 1000 tokens per request significantly improves throughput and reduces latency.
**Action:** When sending notifications to many recipients, always reuse the HTTP client and use batching/multicast APIs where available (e.g., FCM's `registration_ids` for up to 1000 tokens).
