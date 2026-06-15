from app.core.config import settings
from app.utils.http_client import HTTPClient

async def send_push_notification(
    fcm_tokens: list[str],
    title: str,
    body: str,
    data: dict = {}
):
    """
    Optimized FCM notification delivery.
    Uses centralized HTTP client for connection pooling and batches tokens (max 1000)
    to reduce the number of HTTP requests.
    """
    if not settings.FCM_SERVER_KEY or not fcm_tokens:
        return

    client = await HTTPClient.get_client()
    headers = {
        "Authorization": f"key={settings.FCM_SERVER_KEY}",
        "Content-Type": "application/json"
    }

    # Batch tokens into groups of 1000 (FCM Legacy limit)
    # This reduces overhead from O(N) connections/requests to O(N/1000) requests and 1 connection.
    batch_size = 1000
    for i in range(0, len(fcm_tokens), batch_size):
        batch = fcm_tokens[i : i + batch_size]
        payload = {
            "registration_ids": batch,
            "notification": {"title": title, "body": body},
            "data": data
        }
        try:
            await client.post(
                "https://fcm.googleapis.com/fcm/send",
                headers=headers,
                json=payload
            )
        except Exception as e:
            # We don't raise here to ensure one failed batch doesn't block others
            # and because notifications are usually best-effort.
            print(f"Error sending push batch: {e}")
