"""
MongoDB models for achievements
"""
from datetime import datetime
from typing import Optional
from bson import ObjectId


class Achievement:
    """Achievement model for MongoDB"""
    
    def __init__(
        self,
        name: str,
        description: str,
        points: int,
        icon: str,
        id: Optional[str] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None
    ):
        self.id = id or str(ObjectId())
        self.name = name
        self.description = description
        self.points = points
        self.icon = icon
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()

    def to_dict(self):
        """Convert achievement to dictionary for MongoDB"""
        return {
            "_id": self.id,
            "name": self.name,
            "description": self.description,
            "points": self.points,
            "icon": self.icon,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }

    @staticmethod
    def from_dict(data: dict) -> "Achievement":
        """Create achievement from MongoDB document"""
        if data is None:
            return None
        return Achievement(
            id=str(data.get("_id")),
            name=data.get("name"),
            description=data.get("description"),
            points=data.get("points"),
            icon=data.get("icon"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at")
        )
