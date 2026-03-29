from pydantic import BaseModel, EmailStr, Field


class ClienteCreate(BaseModel):
    nome: str = Field(min_length=1)
    email: EmailStr
    limite_credito: float = Field(ge=0)


class ClienteResponse(BaseModel):
    id: int
    nome: str
    email: EmailStr
    limite_credito: float
