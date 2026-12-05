"""Общая фабрика CRUD-роутеров.

Пять ресурсов устроены одинаково, поэтому пять операций
(список, одна запись, создание, частичное обновление, удаление)
описаны здесь один раз, а файлы ресурсов только передают свои модели.
"""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.database import Base, get_db

DB = Annotated[Session, Depends(get_db)]


class ListParams(BaseModel):
    """Параметры GET-списка. Ресурсы наследуют его и добавляют свои фильтры."""

    model_config = ConfigDict(extra="forbid")

    limit: int = Field(100, ge=1, le=500)
    offset: int = Field(0, ge=0)


def conflict(exc: IntegrityError) -> HTTPException:
    """Превращает ошибку целостности PostgreSQL в понятный ответ 409."""
    diag = getattr(exc.orig, "diag", None)
    code = getattr(exc.orig, "sqlstate", None)
    constraint = getattr(diag, "constraint_name", None)
    detail_pg = getattr(diag, "message_detail", None)

    if code == "23505":  # unique_violation
        message = "Запись с таким значением уже существует"
    elif code == "23503":  # foreign_key_violation
        if detail_pg and "is still referenced" in detail_pg:
            message = "Нельзя удалить запись: на неё ссылаются другие записи"
        else:
            message = "Ссылка на несуществующую запись"
    elif code == "23514":  # check_violation
        message = "Значение не прошло проверку ограничения"
    else:
        message = "Конфликт данных"
    return HTTPException(
        status.HTTP_409_CONFLICT,
        detail={"message": message, "constraint": constraint, "db_detail": detail_pg},
    )


def build_crud_router(
    *,
    model: type[Base],
    create_schema: type[BaseModel],
    update_schema: type[BaseModel],
    read_schema: type[BaseModel],
    list_params: type[ListParams] = ListParams,
    name: str,
) -> APIRouter:
    router = APIRouter(prefix=f"/v1/{name}", tags=[name])

    def get_or_404(db: Session, item_id: int):
        obj = db.get(model, item_id)
        if obj is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail=f"{name}: запись {item_id} не найдена")
        return obj

    def commit(db: Session) -> None:
        try:
            db.commit()
        except IntegrityError as exc:
            db.rollback()
            raise conflict(exc) from exc

    @router.get("", response_model=list[read_schema], summary=f"Список {name}")
    def list_items(db: DB, params: Annotated[list_params, Query()]):
        stmt = select(model)
        for field, value in params.model_dump(exclude={"limit", "offset"}, exclude_none=True).items():
            stmt = stmt.where(getattr(model, field) == value)
        stmt = stmt.order_by(model.id).limit(params.limit).offset(params.offset)
        return db.scalars(stmt).all()

    @router.get("/{item_id}", response_model=read_schema, summary=f"Одна запись {name}")
    def get_item(item_id: int, db: DB):
        return get_or_404(db, item_id)

    @router.post("", response_model=read_schema, status_code=status.HTTP_201_CREATED, summary=f"Создать {name}")
    def create_item(payload: create_schema, db: DB):
        obj = model(**payload.model_dump())
        db.add(obj)
        commit(db)
        db.refresh(obj)
        return obj

    @router.patch("/{item_id}", response_model=read_schema, summary=f"Изменить {name}")
    def update_item(item_id: int, payload: update_schema, db: DB):
        obj = get_or_404(db, item_id)
        for field, value in payload.model_dump(exclude_unset=True).items():
            setattr(obj, field, value)
        commit(db)
        db.refresh(obj)
        return obj

    @router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT, summary=f"Удалить {name}")
    def delete_item(item_id: int, db: DB):
        obj = get_or_404(db, item_id)
        db.delete(obj)
        commit(db)
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    return router
