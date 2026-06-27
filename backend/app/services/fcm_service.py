import httpx
from app.core.config import settings

async def send_push_notification(
    fcm_tokens: list[str],
    title: str,
    body: str,
    data: dict = None
):
    """
    Sends push notifications using FCM legacy API with batching (multicast).
    ⚡ Bolt Optimization: Uses a single httpx.AsyncClient and multicast
    (registration_ids) to send to up to 1000 tokens per request.
    """
    if data is None:
        data = {}
    if not settings.FCM_SERVER_KEY or not fcm_tokens:
        return

    headers = {
        "Authorization": f"key={settings.FCM_SERVER_KEY}",
        "Content-Type": "application/json"
    }
    url = "https://fcm.googleapis.com/fcm/send"

    async with httpx.AsyncClient() as client:
        # FCM multicast supports up to 1000 registration IDs per request
        for i in range(0, len(fcm_tokens), 1000):
            batch = fcm_tokens[i : i + 1000]
            payload = {
                "notification": {"title": title, "body": body},
                "data": data
            }
            if len(batch) == 1:
                payload["to"] = batch[0]
            else:
                payload["registration_ids"] = batch

            try:
                await client.post(url, headers=headers, json=payload)
            except Exception as e:
                print(f"Error sending push batch: {e}")
