from fastapi import APIRouter, HTTPException, Depends
from typing import List
from app import schemas, services

router = APIRouter()


@router.post("/", response_model=schemas.ChannelOut)
def create_channel(payload: schemas.ChannelCreate):
    ch = services.channel_service.create_channel(payload)
    return ch


@router.get("/", response_model=List[schemas.ChannelOut])
def list_channels():
    return services.channel_service.list_channels()


@router.post("/{channel_id}/fields", response_model=schemas.FieldOut)
def add_field(channel_id: str, payload: schemas.FieldCreate):
    ch = services.channel_service.add_field(channel_id, payload)
    if not ch:
        raise HTTPException(status_code=404, detail="Channel not found")
    return ch


@router.get("/{channel_id}/fields", response_model=List[schemas.FieldOut])
def list_fields(channel_id: str):
    fields = services.channel_service.list_fields(channel_id)
    if fields is None:
        raise HTTPException(status_code=404, detail="Channel not found")
    return fields


@router.get("/{channel_id}/feeds")
def get_feeds(channel_id: str, results: int = 100):
    feeds = services.channel_service.get_feeds(channel_id, limit=results)
    if feeds is None:
        raise HTTPException(status_code=404, detail="Channel not found")
    return {"channel_id": channel_id, "feeds": feeds}


@router.get("/{channel_id}/feeds/last")
def get_last(channel_id: str):
    last = services.channel_service.get_last(channel_id)
    if last is None:
        raise HTTPException(status_code=404, detail="Channel or feeds not found")
    return last
