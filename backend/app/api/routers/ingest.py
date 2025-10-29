from fastapi import APIRouter, Form, HTTPException
from typing import Dict, Any
from app import services, schemas
from datetime import datetime

router = APIRouter()


@router.post("/update")
async def thingspeak_update(api_key: str = Form(None), channel_id: str = Form(None),
                            **fields: Dict[str, Any]):
    """
    Accepts form data similar to ThingSpeak: either api_key or channel_id and fieldN pairs.
    Example: field1=23&field2=55
    """
    if not api_key and not channel_id:
        raise HTTPException(status_code=400, detail="api_key or channel_id required")

    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "fields": {k: v for k, v in fields.items() if k.startswith("field") or True}
    }

    saved = services.channel_service.ingest_data(channel_id=channel_id, api_key=api_key, data=entry)
    if not saved:
        raise HTTPException(status_code=404, detail="Channel not found or invalid api_key")
    return {"status": "success"}
