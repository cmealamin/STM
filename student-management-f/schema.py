from typing import Optional

from pydantic import BaseModel, Field


class StudentCreate(BaseModel):
    name: str
    english_score: int = Field(ge=0,le=100)
    math_score: int = Field(ge=0,le=100)
    science_score: int = Field(ge=0,le=100)

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    english_score: Optional[int] = None
    math_score: Optional[int] = None
    science_score: Optional[int] = None

class StudentResponse(BaseModel):
    id: int
    name: str
    english_score: int
    math_score: int
    science_score: int
    result: Optional[str] = None
    average: Optional[float] = None
    class Config:
        from_attributes = True