from datetime import datetime

from pydantic import BaseModel, Field


class ApiRecord(BaseModel):
    external_id: str = Field(min_length=3)
    name: str = Field(min_length=2)
    department: str
    hours_balance: float
    risk_score: float = Field(ge=0, le=1)
    updated_at: datetime


class TokenResponse(BaseModel):
    access_token: str
    expires_in: int
