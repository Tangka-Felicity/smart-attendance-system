import httpx
from app.core.config import settings

async def send_push_notification(
    fcm_tokens: list[str],
    title: str,
    body: str,
    data: dict = {}
):
    """
    Sends push notifications via FCM Legacy HTTP API.
    Reuses httpx.AsyncClient and uses multicast (registration_ids) to optimize performance.
    """
    if not settings.FCM_SERVER_KEY or not fcm_tokens:
        return

    # FCM Legacy HTTP API supports up to 1000 registration tokens per request using registration_ids
    # Optimization: Reusing a single client avoids TCP/TLS handshake overhead for every token.
    # Optimization: registration_ids allows batching up to 1000 recipients in a single request.
    batch_size = 1000

    async with httpx.AsyncClient() as client:
        for i in range(0, len(fcm_tokens), batch_size):
            batch = fcm_tokens[i : i + batch_size]
            try:
                payload = {
                    "notification": {"title": title, "body": body},
                    "data": data
                }

                # Use 'to' for single recipient, 'registration_ids' for multiple
                if len(batch) == 1:
                    payload["to"] = batch[0]
                else:
                    payload["registration_ids"] = batch

                await client.post(
                    "https://fcm.googleapis.com/fcm/send",
                    headers={
                        "Authorization": f"key={settings.FCM_SERVER_KEY}",
                        "Content-Type": "application/json"
                    },
                    json=payload
                )
            except Exception as e:
                # Log error but continue with next batch if any
                print(f"Error sending push batch: {e}")
