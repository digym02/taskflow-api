"""Pydantic-модели запросов и ответов.

*Create — тело POST, *Update — тело PATCH (все поля необязательные), *Read — ответ.
В Create/Update запрещены лишние поля (extra="forbid"), поэтому клиент
не может прислать id, created_at, updated_at и другие служебные поля — будет 422.
"""

from datetime import datetime
from typing import Annotated, ClassVar, Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints, model_validator

Role = Literal["operator", "admin"]
Status = Literal["open", "in_progress", "done"]
Priority = Literal["low", "medium", "high"]
Color = Annotated[str, StringConstraints(pattern=r"^#[0-9A-Fa-f]{6}$")]


def text(max_length: int | None = None):
    """Обязательная непустая строка (пробелы по краям обрезаются)."""
    return Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=max_length)]


class InputModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class UpdateModel(InputModel):
    """Базовый класс для PATCH: поля из NOT_NULL нельзя явно сбросить в null."""

    NOT_NULL: ClassVar[set[str]] = set()

    @model_validator(mode="after")
    def _forbid_null(self):
        for name in self.model_fields_set & self.NOT_NULL:
            if getattr(self, name) is None:
                raise ValueError(f"поле '{name}' не может быть null")
        return self


class ReadModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


# ---------- users ----------
class UserCreate(InputModel):
    email: EmailStr = Field(max_length=255)
    display_name: text(255)
    role: Role = "operator"


class UserUpdate(UpdateModel):
    NOT_NULL = {"email", "display_name", "role"}
    email: EmailStr | None = Field(default=None, max_length=255)
    display_name: text(255) | None = None
    role: Role | None = None


class UserRead(ReadModel):
    id: int
    email: str
    display_name: str
    role: str
    created_at: datetime


# ---------- projects ----------
class ProjectCreate(InputModel):
    name: text(200)
    description: str | None = None


class ProjectUpdate(UpdateModel):
    NOT_NULL = {"name"}
    name: text(200) | None = None
    description: str | None = None


class ProjectRead(ReadModel):
    id: int
    name: str
    description: str | None
    created_at: datetime


# ---------- labels ----------
class LabelCreate(InputModel):
    name: text(64)
    color: Color = "#6b7280"


class LabelUpdate(UpdateModel):
    NOT_NULL = {"name", "color"}
    name: text(64) | None = None
    color: Color | None = None


class LabelRead(ReadModel):
    id: int
    name: str
    color: str


# ---------- tasks ----------
class TaskCreate(InputModel):
    project_id: int
    assignee_id: int | None = None
    label_id: int | None = None
    title: text(200)
    description: str | None = None
    status: Status = "open"
    priority: Priority = "medium"


class TaskUpdate(UpdateModel):
    NOT_NULL = {"project_id", "title", "status", "priority"}
    project_id: int | None = None
    assignee_id: int | None = None
    label_id: int | None = None
    title: text(200) | None = None
    description: str | None = None
    status: Status | None = None
    priority: Priority | None = None


class TaskRead(ReadModel):
    id: int
    project_id: int
    assignee_id: int | None
    label_id: int | None
    title: str
    description: str | None
    status: str
    priority: str
    created_at: datetime
    updated_at: datetime


# ---------- comments ----------
class CommentCreate(InputModel):
    task_id: int
    author_id: int
    body: text()


class CommentUpdate(UpdateModel):
    NOT_NULL = {"body"}
    body: text() | None = None


class CommentRead(ReadModel):
    id: int
    task_id: int
    author_id: int
    body: str
    created_at: datetime
