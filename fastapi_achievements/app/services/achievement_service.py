"""
Achievement service with business logic
"""
import logging
from typing import List, Optional, Any
from datetime import datetime

from ..models.achievement import Achievement
from ..schemas.achievement import AchievementCreate, AchievementUpdate

logger = logging.getLogger(__name__)


class AchievementService:
    """Service for achievement business logic"""
    
    def __init__(self, db: Any):
        self.db = db
        self.collection = db["achievements"]

    async def get_all_achievements(self) -> List[Achievement]:
        """Get all achievements"""
        logger.info("Fetching all achievements")
        cursor = self.collection.find()
        achievements = []
        async for doc in cursor:
            achievements.append(Achievement.from_dict(doc))
        return achievements

    async def get_achievement_by_id(self, achievement_id: str) -> Optional[Achievement]:
        """Get achievement by ID"""
        logger.info(f"Fetching achievement with id: {achievement_id}")
        try:
            doc = await self.collection.find_one({"_id": achievement_id})
            if doc is None:
                logger.warning(f"Achievement not found with id: {achievement_id}")
                return None
            return Achievement.from_dict(doc)
        except Exception as e:
            logger.error(f"Error fetching achievement: {e}")
            raise

    async def create_achievement(self, achievement_data: AchievementCreate) -> Achievement:
        """Create new achievement"""
        logger.info(f"Creating new achievement: {achievement_data.name}")
        
        # Check if achievement with same name exists
        existing = await self.collection.find_one({"name": achievement_data.name})
        if existing:
            logger.warning(f"Achievement already exists with name: {achievement_data.name}")
            raise ValueError(f"Achievement already exists with name: {achievement_data.name}")
        
        achievement = Achievement(
            name=achievement_data.name,
            description=achievement_data.description,
            points=achievement_data.points,
            icon=achievement_data.icon
        )
        
        await self.collection.insert_one(achievement.to_dict())
        logger.info(f"Achievement created successfully with id: {achievement.id}")
        return achievement

    async def update_achievement(
        self,
        achievement_id: str,
        achievement_data: AchievementUpdate
    ) -> Optional[Achievement]:
        """Update achievement"""
        logger.info(f"Updating achievement with id: {achievement_id}")
        
        # Check if achievement exists
        existing_doc = await self.collection.find_one({"_id": achievement_id})
        if not existing_doc:
            logger.warning(f"Achievement not found with id: {achievement_id}")
            return None
        
        # Prepare update data
        update_dict = {}
        if achievement_data.name is not None:
            if achievement_data.name != existing_doc["name"]:
                # Check if new name already exists
                name_conflict = await self.collection.find_one({"name": achievement_data.name})
                if name_conflict:
                    raise ValueError(f"Achievement already exists with name: {achievement_data.name}")
            update_dict["name"] = achievement_data.name
        
        if achievement_data.description is not None:
            update_dict["description"] = achievement_data.description
        if achievement_data.points is not None:
            update_dict["points"] = achievement_data.points
        if achievement_data.icon is not None:
            update_dict["icon"] = achievement_data.icon
        
        update_dict["updated_at"] = datetime.now()
        
        await self.collection.update_one(
            {"_id": achievement_id},
            {"$set": update_dict}
        )
        
        updated_doc = await self.collection.find_one({"_id": achievement_id})
        logger.info(f"Achievement updated successfully with id: {achievement_id}")
        return Achievement.from_dict(updated_doc)

    async def delete_achievement(self, achievement_id: str) -> bool:
        """Delete achievement"""
        logger.info(f"Deleting achievement with id: {achievement_id}")
        
        result = await self.collection.delete_one({"_id": achievement_id})
        if result.deleted_count == 0:
            logger.warning(f"Achievement not found with id: {achievement_id}")
            return False
        
        logger.info(f"Achievement deleted successfully with id: {achievement_id}")
        return True

    async def search_by_name(self, name_pattern: str) -> List[Achievement]:
        """Search achievements by name (case-insensitive)"""
        logger.info(f"Searching for achievements with name pattern: {name_pattern}")
        cursor = self.collection.find(
            {"name": {"$regex": name_pattern, "$options": "i"}}
        )
        achievements = []
        async for doc in cursor:
            achievements.append(Achievement.from_dict(doc))
        return achievements

    async def get_by_points_range(
        self,
        min_points: Optional[int] = None,
        max_points: Optional[int] = None
    ) -> List[Achievement]:
        """Get achievements by points range"""
        logger.info(f"Fetching achievements with points between {min_points} and {max_points}")
        
        query = {}
        if min_points is not None:
            query["points"] = {"$gte": min_points}
        if max_points is not None:
            if "points" in query:
                query["points"]["$lte"] = max_points
            else:
                query["points"] = {"$lte": max_points}
        
        cursor = self.collection.find(query)
        achievements = []
        async for doc in cursor:
            achievements.append(Achievement.from_dict(doc))
        return achievements
