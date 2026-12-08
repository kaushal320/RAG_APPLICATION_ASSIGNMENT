from datetime import datetime, timezone
from typing import Any

from pymongo import MongoClient
from pymongo.collection import Collection

from app.config import settings

client: MongoClient[dict[str, Any]] = MongoClient(settings.mongodb_uri)
database = client[settings.mongodb_db]
documents: Collection[dict[str, Any]] = database["documents"]
bookings: Collection[dict[str, Any]] = database["bookings"]


def utcnow() -> datetime:
    return datetime.now(timezone.utc)
