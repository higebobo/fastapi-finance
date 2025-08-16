from typing import Optional

from sqlmodel import Field, SQLModel


class IndexBase(SQLModel):
    name: str = Field(index=True)
    secret_name: str
    age: Optional[int] = Field(default=None, index=True)


class Index(IndexBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


class IndexCreate(IndexBase):
    pass


class IndexRead(IndexBase):
    id: int


class IndexUpdate(SQLModel):
    name: Optional[str] = None
    secret_name: Optional[str] = None
    age: Optional[int] = None
