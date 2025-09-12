
from datetime import datetime
from pydantic import BaseModel
from typing import Optional

class UpdateProductReview(BaseModel):
    name: Optional[str]
    product: Optional[str]
    rating: Optional[float]
    review: Optional[str]
    date: Optional[datetime]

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
