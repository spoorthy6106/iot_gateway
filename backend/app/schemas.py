from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List


class FieldCreate(BaseModel):
    name: str
    key: str


class FieldOut(FieldCreate):
    id: str


class ChannelCreate(BaseModel):
    name: str
    description: Optional[str] = None


class ChannelOut(BaseModel):
    id: str
    name: str
    description: Optional[str]
    api_key: Optional[str]
    fields: List[FieldOut] = []


class DataPoint(BaseModel):
    timestamp: str
    fields: Dict[str, Any]
