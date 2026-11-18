from queue import Full

from sqlmodel import Field , SQLModel

class Account(SQLModel, table=True):
    user_id: int | None = Field(default=None, primary_key=True)
    username: str
    password: str

class Order(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    sir: str
    course: str
    year: str
    gender: str
    mandatory: str
    naay_uni: str
    crocs: str
    coffee: str
    adbms: str