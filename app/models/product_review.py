

from datetime import datetime

from beanie import Document
from pydantic import BaseModel
from typing import Optional


class ProductReview(Document):
    name: str
    product: str
    rating: float
    review: str
    date: datetime = datetime.now()



    class Settings:
        name = "product_review"

    class Config:
        schema_extra = {
            "example": {
                "name": "none",
                "product": "none",
                "rating": int,
                "review": "none",
                "date": datetime.now()
            }
        }

      