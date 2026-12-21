from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import UUID, uuid4

from pydantic import BaseModel, Field, ConfigDict


class EventSource(str, Enum):
    GITHUB = "github"
    JIRA = "jira"
    SLACK = "slack"
    IDE = "ide"


class ActivityEvent(BaseModel):
    model_config = ConfigDict(use_enum_values=True)

    event_id: UUID = Field(default_factory=uuid4)
    source: EventSource
    event_type: str
    actor_id: str
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    project_id: str | None = None
    duration_seconds: float | None = Field(default=None, ge=0)
    metadata: dict[str, Any] = Field(default_factory=dict)
