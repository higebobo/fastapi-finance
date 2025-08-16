from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select

from app.models.index import Index, IndexCreate, IndexRead, IndexUpdate
from app.services.db import get_session

router = APIRouter()


@router.post("/", response_model=IndexRead)
def create_Index(*, session: Session = Depends(get_session), Index: IndexCreate):
    db_Index = Index.model_validate(Index)
    session.add(db_Index)
    session.commit()
    session.refresh(db_Index)

    return db_Index


@router.get("/", response_model=List[IndexRead])
def read_Indexes(
    *,
    session: Session = Depends(get_session),
    offset: int = 0,
    limit: int = Query(default=100, lte=100),
):
    Indexes = session.exec(select(Index).offset(offset).limit(limit)).all()

    return Indexes


@router.get("/{Index_id}", response_model=IndexRead)
def read_Index(*, session: Session = Depends(get_session), Index_id: int):
    Index = session.get(Index, Index_id)
    if not Index:
        raise HTTPException(status_code=404, detail="Index not found")

    return Index


@router.patch("/{Index_id}", response_model=IndexRead)
def update_Index(
    *, session: Session = Depends(get_session), Index_id: int, Index: IndexUpdate
):
    db_Index = session.get(Index, Index_id)
    if not db_Index:
        raise HTTPException(status_code=404, detail="Index not found")
    Index_data = Index.model_dump(exclude_unset=True)
    for key, value in Index_data.items():
        setattr(db_Index, key, value)
    session.add(db_Index)
    session.commit()
    session.refresh(db_Index)

    return db_Index


@router.delete("/{Index_id}")
def delete_Index(*, session: Session = Depends(get_session), Index_id: int):

    Index = session.get(Index, Index_id)
    if not Index:
        raise HTTPException(status_code=404, detail="Index not found")
    session.delete(Index)
    session.commit()

    return {"ok": True}
