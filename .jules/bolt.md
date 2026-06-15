## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-15 - [Connection Pooling and FCM Batching]
**Learning:** Creating a new `httpx.AsyncClient` for every outbound request (Face++, FCM, etc.) creates significant latency due to repeated TCP/TLS handshakes. Centralizing the client in the FastAPI lifespan allows for effective connection pooling. Additionally, using the FCM `registration_ids` field for batching reduces network overhead from O(N) to O(N/1000).
**Action:** Always use the centralized `HTTPClient` for outbound requests and batch FCM notifications to minimize latency and resource consumption.
