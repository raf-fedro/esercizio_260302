"""
Achievement API routes with automatic documentation
"""
import logging
from typing import List, Optional, Any
from fastapi import APIRouter, HTTPException, Depends, Query, Path, status

from ..database import get_database
from ..services.achievement_service import AchievementService
from ..schemas.achievement import (
    AchievementCreate,
    AchievementUpdate,
    AchievementResponse,
    AchievementListResponse
)

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/v1/achievements",
    tags=["Achievements"],
    responses={
        404: {"description": "Achievement not found"},
        500: {"description": "Internal server error"}
    }
)


@router.get(
    "",
    response_model=AchievementListResponse,
    name="Get All Achievements",
    description="Retrieve all achievements from the database",
    summary="Get all achievements",
    responses={
        200: {
            "description": "List of all achievements",
            "model": AchievementListResponse
        }
    }
)
async def get_all_achievements(db: Any = Depends(get_database)):
    """Retrieve all achievements. Returns a list of all achievements in the system."""
    try:
        service = AchievementService(db)
        achievements = await service.get_all_achievements()
        return AchievementListResponse(
            total=len(achievements),
            items=[
                AchievementResponse(
                    id=a.id,
                    name=a.name,
                    description=a.description,
                    points=a.points,
                    icon=a.icon,
                    created_at=a.created_at,
                    updated_at=a.updated_at
                )
                for a in achievements
            ]
        )
    except Exception as e:
        logger.error(f"Error fetching all achievements: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get(
    "/{achievement_id}",
    response_model=AchievementResponse,
    name="Get Achievement by ID",
    description="Retrieve a specific achievement by its unique ID",
    summary="Get achievement by ID"
)
async def get_achievement(
    achievement_id: str = Path(..., description="Unique achievement identifier"),
    db: Any = Depends(get_database)
):
    """Get achievement by ID. Returns the achievement details if found."""
    try:
        service = AchievementService(db)
        achievement = await service.get_achievement_by_id(achievement_id)
        if not achievement:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Achievement not found with id: {achievement_id}"
            )
        return AchievementResponse(
            id=achievement.id,
            name=achievement.name,
            description=achievement.description,
            points=achievement.points,
            icon=achievement.icon,
            created_at=achievement.created_at,
            updated_at=achievement.updated_at
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching achievement: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.post(
    "",
    response_model=AchievementResponse,
    name="Create Achievement",
    description="Create a new achievement with provided details",
    summary="Create new achievement",
    status_code=status.HTTP_201_CREATED
)
async def create_achievement(
    achievement: AchievementCreate,
    db: Any = Depends(get_database)
):
    """Create a new achievement. Returns the created achievement with its ID and timestamps."""
    try:
        service = AchievementService(db)
        new_achievement = await service.create_achievement(achievement)
        return AchievementResponse(
            id=new_achievement.id,
            name=new_achievement.name,
            description=new_achievement.description,
            points=new_achievement.points,
            icon=new_achievement.icon,
            created_at=new_achievement.created_at,
            updated_at=new_achievement.updated_at
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error creating achievement: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.put(
    "/{achievement_id}",
    response_model=AchievementResponse,
    name="Update Achievement",
    description="Update an existing achievement",
    summary="Update achievement"
)
async def update_achievement(
    achievement_id: str = Path(..., description="Unique achievement identifier"),
    achievement_update: AchievementUpdate = None,
    db: Any = Depends(get_database)
):
    """Update an achievement. Returns the updated achievement."""
    try:
        service = AchievementService(db)
        updated = await service.update_achievement(achievement_id, achievement_update)
        if not updated:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Achievement not found with id: {achievement_id}"
            )
        return AchievementResponse(
            id=updated.id,
            name=updated.name,
            description=updated.description,
            points=updated.points,
            icon=updated.icon,
            created_at=updated.created_at,
            updated_at=updated.updated_at
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating achievement: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.delete(
    "/{achievement_id}",
    name="Delete Achievement",
    description="Delete an achievement from the database",
    summary="Delete achievement",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_achievement(
    achievement_id: str = Path(..., description="Unique achievement identifier"),
    db: Any = Depends(get_database)
):
    """Delete an achievement. Returns no content on successful deletion."""
    try:
        service = AchievementService(db)
        deleted = await service.delete_achievement(achievement_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Achievement not found with id: {achievement_id}"
            )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting achievement: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get(
    "/search/by-name",
    response_model=AchievementListResponse,
    name="Search Achievements",
    description="Search achievements by name pattern (case-insensitive)",
    summary="Search by name"
)
async def search_achievements(
    name: str = Query(..., min_length=1, description="Name pattern to search"),
    db: Any = Depends(get_database)
):
    """Search achievements by name pattern. Returns all achievements matching the search."""
    try:
        service = AchievementService(db)
        achievements = await service.search_by_name(name)
        return AchievementListResponse(
            total=len(achievements),
            items=[
                AchievementResponse(
                    id=a.id,
                    name=a.name,
                    description=a.description,
                    points=a.points,
                    icon=a.icon,
                    created_at=a.created_at,
                    updated_at=a.updated_at
                )
                for a in achievements
            ]
        )
    except Exception as e:
        logger.error(f"Error searching achievements: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )


@router.get(
    "/filter/by-points",
    response_model=AchievementListResponse,
    name="Filter by Points",
    description="Filter achievements by points range",
    summary="Filter by points"
)
async def filter_by_points(
    min_points: Optional[int] = Query(None, ge=0, le=1000, description="Minimum points"),
    max_points: Optional[int] = Query(None, ge=0, le=1000, description="Maximum points"),
    db: Any = Depends(get_database)
):
    """Filter achievements by points range. Returns achievements within the range."""
    try:
        if min_points is not None and max_points is not None and min_points > max_points:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="min_points must be less than or equal to max_points"
            )
        
        service = AchievementService(db)
        achievements = await service.get_by_points_range(min_points, max_points)
        return AchievementListResponse(
            total=len(achievements),
            items=[
                AchievementResponse(
                    id=a.id,
                    name=a.name,
                    description=a.description,
                    points=a.points,
                    icon=a.icon,
                    created_at=a.created_at,
                    updated_at=a.updated_at
                )
                for a in achievements
            ]
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error filtering achievements: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
