from sqlmodel import Field, SQLModel


class Lead(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str 
    phone: str | None = None
    email: str | None = None
    address: str | None = None
    description: str | None = None