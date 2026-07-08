import httpx
from app.core.config import settings
from app.core.http_client import get_http_client

async def send_push_notification(
    fcm_tokens: list[str],
    title: str,
    body: str,
    data: dict = {}
):
    """
    Sends push notifications using FCM Legacy HTTP API.
    Optimized to use shared HTTP client and multicast (batching up to 1000 tokens).
    """
    if not settings.FCM_SERVER_KEY or not fcm_tokens:
        return

    client = await get_http_client()
    headers = {
        "Authorization": f"key={settings.FCM_SERVER_KEY}",
        "Content-Type": "application/json"
    }

    # FCM legacy multicast limit is 1000 registration IDs per request
    batch_size = 1000
    for i in range(0, len(fcm_tokens), batch_size):
        batch = fcm_tokens[i:i + batch_size]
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
            print(f"Error sending push batch: {e}")
