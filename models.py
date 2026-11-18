from queue import Full
import hashlib
from sqlmodel import Field , SQLModel

class Users(SQLModel, table=True):
    user_id: int | None = Field(default=None, primary_key=True)
    username: str
    password: str

class Menu(SQLModel, table=True):
    drink_id: int | None = Field(default=None, primary_key=True)
    drink_name: str
    size_available: str
    flavor: str
    price: float
