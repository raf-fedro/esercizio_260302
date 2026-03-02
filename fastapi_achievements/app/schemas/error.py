"""
Error response schemas
"""
from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime


class ErrorResponse(BaseModel):
    """Standard error response format"""
    timestamp: datetime = None
    status_code: int
    error: str
    message: str
    detail: Optional[str] = None
    path: Optional[str] = None
    validation_errors: Optional[Dict[str, Any]] = None

    def __init__(self, **data):
        if 'timestamp' not in data:
            data['timestamp'] = datetime.now()
        super().__init__(**data)


class ValidationErrorResponse(ErrorResponse):
    """Validation error response with field-specific errors"""
    pass
