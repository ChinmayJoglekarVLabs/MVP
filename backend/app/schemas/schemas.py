from datetime import datetime
from typing import Optional, Any
from pydantic import BaseModel, EmailStr


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    email: str
    role: str


class DatasetCreate(BaseModel):
    name: str
    description: str = ""
    tags: str = ""
    source_type: str


class DatasetOut(BaseModel):
    id: int
    name: str
    description: str
    owner_id: int
    tags: str
    source_type: str
    schema_json: str
    status: str
    created_at: datetime


class JobCreate(BaseModel):
    dataset_id: int
    connector_type: str


class JobOut(BaseModel):
    id: int
    dataset_id: int
    connector_type: str
    status: str
    logs: str


class AnalysisResult(BaseModel):
    dataset_id: int
    metric: str
    data: Any


class InsightRequest(BaseModel):
    dataset_id: int
    analysis_summary: str


class InsightResponse(BaseModel):
    title: str
    observations: list[str]
    next_steps: list[str]


class DashboardCreate(BaseModel):
    name: str
    config_json: str


class DashboardOut(BaseModel):
    id: int
    name: str
    config_json: str
    owner_id: int
    created_at: datetime
