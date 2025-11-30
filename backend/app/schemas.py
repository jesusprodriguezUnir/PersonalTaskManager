from pydantic import BaseModel
from typing import Optional, List, Any
from datetime import datetime

class ItemBase(BaseModel):
    url: str
    title: str
    description: Optional[str] = None
    image_url: Optional[str] = None
    category: Optional[str] = None
    tags: List[str] = []

class ItemCreate(ItemBase):
    pass

class Item(ItemBase):
    id: str
    user_id: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

class PreviewRequest(BaseModel):
    url: str

class PreviewResponse(BaseModel):
    title: str
    description: str
    image_url: Optional[str] = None
    site_name: str
    original_url: str
