from fastapi import APIRouter, HTTPException, Depends
from typing import List
from app.schemas import Item, ItemCreate, PreviewRequest, PreviewResponse
from app.services.scraper import scrape_url
from app.services.classifier import categorize_content

router = APIRouter(
    prefix="/items",
    tags=["items"]
)

# Mock database for MVP (since we might not have Supabase connected yet)
fake_items_db = []

@router.post("/preview", response_model=PreviewResponse)
async def preview_link(request: PreviewRequest):
    """
    Scrapes the URL to get metadata (title, description, image).
    """
    data = await scrape_url(request.url)
    return data

@router.get("/", response_model=List[Item])
async def read_items():
    return fake_items_db

from datetime import datetime

import logging
import sys

# Configure logging
logging.basicConfig(stream=sys.stderr, level=logging.INFO)
logger = logging.getLogger("api")

@router.post("/", response_model=Item)
async def create_item(item: ItemCreate):
    logger.info(f"Received item: {item}")
    try:
        new_item = item.model_dump()
        
        # 1. Auto-categorize if not provided
        if not new_item.get("category"):
            try:
                classification = categorize_content(new_item["title"], new_item.get("description") or "")
                new_item["category"] = classification["category"]
                new_item["tags"] = classification["tags"]
            except Exception as e:
                logger.error(f"Classification failed: {e}")
                new_item["category"] = "General"
                new_item["tags"] = []
        
        # 2. Save to DB (Mock)
        new_item["id"] = str(len(fake_items_db) + 1)
        new_item["user_id"] = "user_123" # Mock user
        new_item["status"] = "inbox"
        new_item["created_at"] = datetime.now()
        
        logger.info(f"Saving item: {new_item}")
        fake_items_db.append(new_item)
        return new_item
    except Exception as e:
        logger.error(f"Error processing item: {e}", exc_info=True)
        raise e
