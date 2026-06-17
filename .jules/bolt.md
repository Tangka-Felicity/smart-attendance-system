## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-06-17 - [HTTP Client Connection Pooling and FCM Batching]
**Learning:** Creating a new `httpx.AsyncClient` for every external API call (FCM, Face++) adds significant overhead due to TCP/TLS handshakes. Centralizing client management via FastAPI lifespan and using FCM's `registration_ids` for batching (up to 1000 tokens) reduces network latency and prevents resource exhaustion.
**Action:** Use a shared `AsyncClient` for all external service integrations and always batch notification tokens when sending push notifications to large groups.
