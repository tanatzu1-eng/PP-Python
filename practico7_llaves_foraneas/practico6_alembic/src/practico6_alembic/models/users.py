from sqlmodel import SQLModel, Field


class UserBase(SQLModel):
    nombre: str = Field(min_length = 3, max_length = 30, unique = True)
    email: str = Field(min_length = 11, max_length = 50, unique = True)
    activo: bool = Field(default = True)

class User(UserBase, table = True):
    id: int | None = Field(default = None, primary_key = True)
    hashed_password: str

class UserCreate(UserBase):
    password: str = Field(min_length = 10, max_length = 30)

class UserPublic(UserBase):
    id: int
