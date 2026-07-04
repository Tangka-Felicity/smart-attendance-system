from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user
from app.db.session import get_db
from app.models.models import Notification

router = APIRouter(prefix="/notifications", tags=["notifications"])


@router.get("")
@router.get("/", include_in_schema=False)
async def list_notifications(
    limit: int = Query(50, gt=0),
    offset: int = Query(0, ge=0),
    db: AsyncSession = Depends(get_db),
    current=Depends(get_current_user()),
):
    user_id = current.get("id")
    q = (
        select(Notification)
        .where(Notification.recipient_id == user_id)
        .order_by(Notification.sent_at.desc())
        .limit(limit)
        .offset(offset)
    )
    res = await db.execute(q)
    notifications = res.scalars().all()

    # Optimization: Use func.count() to get unread count at database level.
    # This avoids fetching all unread notifications into memory,
    # reducing O(N) memory/transfer to O(1).
    q2 = (
        select(func.count())
        .select_from(Notification)
        .where(
            Notification.recipient_id == user_id,
            Notification.read_at.is_(None)
        )
    )
    res2 = await db.execute(q2)
    unread_count = res2.scalar() or 0

    return {"notifications": notifications, "unread_count": unread_count}


@router.put("/{notification_id}/read")
@router.put("/{notification_id}/read/", include_in_schema=False)
async def mark_read(
    notification_id: str,
    db: AsyncSession = Depends(get_db),
    current=Depends(get_current_user()),
):
    notif = await db.get(Notification, notification_id)
    if not notif:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    if notif.recipient_id != current.get("id"):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN)
    notif.read_at = datetime.now(tz=timezone.utc)
    await db.flush()
    return notif
