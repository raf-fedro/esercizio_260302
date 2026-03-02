"""
Initialize sample data in MongoDB
"""
import asyncio
import logging
from motor.motor_asyncio import AsyncClient
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MONGODB_URL = "mongodb://admin:password@mongodb:27017"
DATABASE_NAME = "achievements_db"


async def init_sample_data():
    """Initialize database with sample achievements"""
    client = AsyncClient(MONGODB_URL)
    try:
        db = client[DATABASE_NAME]
        collection = db["achievements"]
        
        # Check if data exists
        count = await collection.count_documents({})
        if count > 0:
            logger.info(f"Database already contains {count} achievements. Skipping initialization.")
            return
        
        logger.info("Initializing database with sample achievements...")
        
        sample_achievements = [
            {
                "_id": "achievement_001",
                "name": "First Victory",
                "description": "Win your first match against any opponent",
                "points": 100,
                "icon": "trophy-gold.png",
                "created_at": datetime.now(),
                "updated_at": datetime.now()
            },
            {
                "_id": "achievement_002",
                "name": "Speed Demon",
                "description": "Complete a match in under 2 minutes",
                "points": 150,
                "icon": "lightning-bolt.png",
                "created_at": datetime.now(),
                "updated_at": datetime.now()
            },
            {
                "_id": "achievement_003",
                "name": "Perfectionist",
                "description": "Achieve a perfect score in any match",
                "points": 250,
                "icon": "star-perfect.png",
                "created_at": datetime.now(),
                "updated_at": datetime.now()
            },
            {
                "_id": "achievement_004",
                "name": "Streak Master",
                "description": "Win 5 consecutive matches",
                "points": 200,
                "icon": "fire-streak.png",
                "created_at": datetime.now(),
                "updated_at": datetime.now()
            },
            {
                "_id": "achievement_005",
                "name": "Collection Enthusiast",
                "description": "Unlock 10 different achievements",
                "points": 300,
                "icon": "medal-multiple.png",
                "created_at": datetime.now(),
                "updated_at": datetime.now()
            }
        ]
        
        result = await collection.insert_many(sample_achievements)
        logger.info(f"Successfully inserted {len(result.inserted_ids)} sample achievements")
        
    except Exception as e:
        logger.error(f"Error initializing data: {e}")
        raise
    finally:
        client.close()


if __name__ == "__main__":
    asyncio.run(init_sample_data())
