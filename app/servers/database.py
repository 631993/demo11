

from beanie import init_beanie
import motor.motor_asyncio

from app.models.product_review import ProductReview


async def init_db():
    client = motor.motor_asyncio.AsyncIOMotorClient(
        "mongodb+srv://research:1234@cluster0.tgjobq2.mongodb.net/product_review?retryWrites=true&w=majority&appName=Cluster0"
    )
    db = client.get_default_database()
    await init_beanie(database=db, document_models=[ProductReview])
    

   