import httpx
from app.core.config import settings

async def send_push_notification(
    fcm_tokens: list[str],
    title: str,
    body: str,
    data: dict = {}
):
    """
    Sends push notifications using FCM legacy HTTP API.
    Optimized to reuse httpx.AsyncClient and use multicast (registration_ids) for batching.
    """
    if not settings.FCM_SERVER_KEY or not fcm_tokens:
        return

    # Use a single AsyncClient for all requests in this call to reuse connections
    async with httpx.AsyncClient(timeout=10.0) as client:
        # FCM legacy multicast limit is 1000 registration IDs per request
        for i in range(0, len(fcm_tokens), 1000):
            batch = fcm_tokens[i:i+1000]
            try:
                await client.post(
                    "https://fcm.googleapis.com/fcm/send",
                    headers={
                        "Authorization": f"key={settings.FCM_SERVER_KEY}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "registration_ids": batch,
                        "notification": {"title": title, "body": body},
                        "data": data
                    }
                )
            except Exception as e:
                # Log error but continue with next batch if any
                print(f"Error sending FCM push batch: {e}")
