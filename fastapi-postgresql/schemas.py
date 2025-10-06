from pydantic import BaseModel

# Campos comunes
class BookBase(BaseModel):
    title: str
    author: str
    description: str | None = None   # opcional
    year: int | None = 2024          # por defecto 2024 si no se envía

# Para crear un nuevo libro (hereda de BookBase)
class BookCreate(BookBase):
    pass

# Para mostrar un libro completo (incluye id)
class Book(BookBase):
    id: int

    class Config:
        # orm_mode = True   # Si usas Pydantic v1.x
        from_attributes = True  # Para Pydantic v2.x*