import httpx
from app.core.config import settings

async def send_push_notification(
    fcm_tokens: list[str],
    title: str,
    body: str,
    data: dict = {}
):
    if not settings.FCM_SERVER_KEY:
        return

    # Legacy FCM multicast allows up to 1000 registration_ids per request
    # This significantly reduces network overhead by batching notifications
    batch_size = 1000
    async with httpx.AsyncClient() as client:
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
