from app.core.config import settings
from app.utils.http_client import HTTPClient

async def send_push_notification(
    fcm_tokens: list[str],
    title: str,
    body: str,
    data: dict = {}
):
    if not settings.FCM_SERVER_KEY:
        return

    # Optimization: Reuse a single HTTPClient and batch tokens into groups of 1000
    # using the FCM Legacy 'registration_ids' field. This reduces the number of
    # requests from O(N) to O(N/1000).
    client = await HTTPClient.get_client()

    # Batch size for FCM legacy API is 1000 tokens
    batch_size = 1000
    for i in range(0, len(fcm_tokens), batch_size):
        batch = fcm_tokens[i : i + batch_size]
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
            print(f"Error sending push batch: {e}")
