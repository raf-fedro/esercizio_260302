"""
Pydantic schemas for Achievement validation and documentation
"""
from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime


class AchievementBase(BaseModel):
    """Base schema with common achievement fields"""
    name: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="Achievement name",
        example="First Victory"
    )
    description: str = Field(
        ...,
        min_length=10,
        max_length=500,
        description="Achievement description",
        example="Win your first match against any opponent"
    )
    points: int = Field(
        ...,
        ge=0,
        le=1000,
        description="Points awarded for achievement",
        example=100
    )
    icon: str = Field(
        ...,
        min_length=2,
        max_length=255,
        description="Icon identifier or URL",
        example="trophy-gold.png"
    )

    @field_validator('name', 'description', 'icon')
    @classmethod
    def strip_whitespace(cls, v):
        """Strip leading and trailing whitespace"""
        if isinstance(v, str):
            return v.strip()
        return v

    @field_validator('points')
    @classmethod
    def validate_points(cls, v):
        """Validate points is within range"""
        if v < 0:
            raise ValueError('Points must be non-negative')
        if v > 1000:
            raise ValueError('Points must not exceed 1000')
        return v


class AchievementCreate(AchievementBase):
    """Schema for creating new achievements"""
    pass


class AchievementUpdate(BaseModel):
    """Schema for updating achievements - all fields optional"""
    name: Optional[str] = Field(
        None,
        min_length=2,
        max_length=100,
        description="Achievement name"
    )
    description: Optional[str] = Field(
        None,
        min_length=10,
        max_length=500,
        description="Achievement description"
    )
    points: Optional[int] = Field(
        None,
        ge=0,
        le=1000,
        description="Points awarded"
    )
    icon: Optional[str] = Field(
        None,
        min_length=2,
        max_length=255,
        description="Icon identifier or URL"
    )


class AchievementResponse(AchievementBase):
    """Schema for achievement responses"""
    id: str = Field(..., description="Achievement unique identifier", example="507f1f77bcf86cd799439011")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    model_config = {
        "json_schema_extra": {
            "example": {
                "id": "507f1f77bcf86cd799439011",
                "name": "First Victory",
                "description": "Win your first match against any opponent",
                "points": 100,
                "icon": "trophy-gold.png",
                "created_at": "2026-03-02T10:30:00",
                "updated_at": "2026-03-02T10:30:00"
            }
        }
    }


class AchievementListResponse(BaseModel):
    """Schema for list of achievements"""
    total: int = Field(..., description="Total number of achievements")
    items: list[AchievementResponse] = Field(..., description="List of achievements")

    model_config = {
        "json_schema_extra": {
            "example": {
                "total": 2,
                "items": [
                    {
                        "id": "507f1f77bcf86cd799439011",
                        "name": "First Victory",
                        "description": "Win your first match against any opponent",
                        "points": 100,
                        "icon": "trophy-gold.png",
                        "created_at": "2026-03-02T10:30:00",
                        "updated_at": "2026-03-02T10:30:00"
                    }
                ]
            }
        }
    }
