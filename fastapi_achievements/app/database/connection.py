"""
MongoDB connection management
"""
import logging
from typing import Optional, Any
import motor.motor_asyncio

logger = logging.getLogger(__name__)


class MongoDB:
    """MongoDB connection handler"""
    
    client: Optional[Any] = None
    database: Optional[Any] = None

    @classmethod
    async def connect_db(cls, mongo_url: str, database_name: str):
        """Establish MongoDB connection"""
        logger.info(f"Connecting to MongoDB at {mongo_url}/{database_name}")
        cls.client = motor.motor_asyncio.AsyncClient(mongo_url)
        cls.database = cls.client[database_name]
        
        # Verify connection
        try:
            await cls.client.admin.command('ping')
            logger.info("MongoDB connection successful")
        except Exception as e:
            logger.error(f"MongoDB connection failed: {e}")
            raise

    @classmethod
    async def close_db(cls):
        """Close MongoDB connection"""
        if cls.client:
            logger.info("Closing MongoDB connection")
            cls.client.close()

    @classmethod
    def get_db(cls) -> Any:
        """Get database instance"""
        if cls.database is None:
            raise RuntimeError("Database not initialized. Call connect_db first.")
        return cls.database


async def get_database() -> Any:
    """Dependency for getting database instance"""
    return MongoDB.get_db()
