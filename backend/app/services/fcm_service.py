import httpx
from app.core.config import settings
from app.core.http_client import AsyncHttpClient

async def send_push_notification(
    fcm_tokens: list[str],
    title: str,
    body: str,
    data: dict = {}
):
    """
    Sends push notifications using FCM Legacy API.
    Optimized to use a shared HTTP client and multicast (batching) up to 1000 tokens per request.
    """
    if not settings.FCM_SERVER_KEY or not fcm_tokens:
        return

    client = await AsyncHttpClient.get_client()
    url = "https://fcm.googleapis.com/fcm/send"
    headers = {
        "Authorization": f"key={settings.FCM_SERVER_KEY}",
        "Content-Type": "application/json"
    }

    # FCM Legacy multicast limit is 1000 registration IDs per payload
    chunk_size = 1000
    for i in range(0, len(fcm_tokens), chunk_size):
        chunk = fcm_tokens[i:i + chunk_size]
        payload = {
            "registration_ids": chunk,
            "notification": {"title": title, "body": body},
            "data": data
        }

        try:
            await client.post(url, headers=headers, json=payload, timeout=10.0)
        except Exception as e:
            print(f"Error sending push chunk: {e}")
