## 2025-05-14 - [Analytics Aggregation Optimization]
**Learning:** In-memory aggregation of database records (fetching all records then processing in Python) was a significant bottleneck in the analytics module. Moving these computations to the database using SQL aggregation functions (func.avg, func.sum, func.count) reduces memory usage from O(N) to O(1) and minimizes data transfer.
**Action:** Always prefer SQL-level aggregation for reports and analytics endpoints instead of fetching and processing large result sets in the application layer.

## 2025-05-15 - [Shared HTTP Client and Token Caching]
**Learning:** Recreating `httpx.AsyncClient` and refreshing OAuth tokens for every request is a major performance bottleneck. Using a centralized client with connection pooling and implementing in-memory caching for external service tokens drastically reduces latency and overhead. Multicast batching for FCM further optimizes bulk operations.
**Action:** Centralize HTTP client management in application lifespan and cache expensive authentication tokens with proper expiration logic.
