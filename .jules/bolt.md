## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2026-06-21 - [FCM Notification Batching]
**Learning:** Creating a new `httpx.AsyncClient` inside a loop for push notifications was causing significant TCP/TLS handshake overhead. Additionally, sending notifications individually was inefficient. Batching up to 1,000 tokens using the FCM Legacy API's `registration_ids` field and reusing a single client reduces the number of requests from O(N) to O(N/1000) and keeps connections warm.
**Action:** Always reuse HTTP clients for multiple requests and leverage multicast/batching features in third-party APIs whenever possible.
