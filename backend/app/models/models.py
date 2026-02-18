from datetime import datetime
from enum import Enum
from typing import Optional
from sqlmodel import SQLModel, Field


class Role(str, Enum):
    admin = "admin"
    datageek = "datageek"
    analyst = "analyst"


class DatasetStatus(str, Enum):
    draft = "Draft"
    ingesting = "Ingesting"
    ready = "Ready"
    failed = "Failed"


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True)
    hashed_password: str
    role: Role
    client_name: Optional[str] = None
    plan_tier: Optional[str] = None
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Dataset(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: str = ""
    owner_id: int = Field(index=True)
    tags: str = ""
    source_type: str
    schema_json: str = "{}"
    status: DatasetStatus = DatasetStatus.draft
    created_at: datetime = Field(default_factory=datetime.utcnow)


class DatasetVersion(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    dataset_id: int = Field(index=True)
    version: int
    raw_path: str
    curated_path: Optional[str] = None
    lineage: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


class IngestionJob(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    dataset_id: int = Field(index=True)
    connector_type: str
    status: str = "queued"
    logs: str = ""
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class Dashboard(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    owner_id: int
    config_json: str
    created_at: datetime = Field(default_factory=datetime.utcnow)


class AuditLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    actor_id: int
    action: str
    payload: str = "{}"
    created_at: datetime = Field(default_factory=datetime.utcnow)
