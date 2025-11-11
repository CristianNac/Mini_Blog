
from fastapi import Form
from pydantic import BaseModel, Field, field_validator, EmailStr, ConfigDict
from typing import Optional, List,Union, Literal, Annotated

class Tag(BaseModel):
    name: str = Field(..., min_length=2, max_length=30, description='Nombre de la etiqueta')
    model_config = ConfigDict(from_attributes=True)    #Permite aceptar objetos del ORM, no solo diccionarios

class Author(BaseModel):
    name: str 
    email: EmailStr 
    model_config = ConfigDict(from_attributes=True)

class PostBase(BaseModel):
    title:str
    content:Optional[str]='Contenido no disponible'
    tags: Optional[List[Tag]] = Field(default_factory=list) #[]
    author: Optional[Author] = None
    image_url: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class PostCreate(BaseModel):
    title:str = Field(
        ...,
        min_length  = 3,
        max_length  = 100,
        description = "Título del post (mínimo 3 caracteres, máximo 100)",
        examples    = ["Mi primer post con FastAPI"] 
    )
    content: Optional[str] = Field( 
        default     = 'contenido no disponible',
        min_length  = 10,
        description = 'Mínimo 10 caracteres',
        examples = ["Este es un contenido válido porque tiene 10 caracteres o más"]
    )
    tags: List[Tag] = Field(default_factory=list) #[]
    # author: Optional[Author] = None

    @field_validator("title")
    @classmethod 
    def not_allowed_title(cls, value:str) -> str:
        lista = ['spam','PalabraInadecuada1','PalabraInadecuada2']
        for i in lista:
            if i in value.lower():
                raise ValueError(f'El título no puede contener la palabra {i}')
        return value
    
    @classmethod
    def as_form(
        cls,
        title: Annotated[str, Form(min_length=3)],
        content: Annotated[str, Form(min_length=20)],
        tags: Annotated[Optional[List], Form()] = None
    ):
        tag_objs = [Tag(name=t) for t in (tags or [])]
        return cls(title = title, content = content, tags = tag_objs)
        

class PostUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=3,max_length=100)
    content: Optional[str] = None

class PostPublic(PostBase):
    id: int  

    model_config = ConfigDict(from_attributes = True)      

class PostSummary(BaseModel):
    id: int
    title: str

    model_config = ConfigDict(from_attributes=True)

class PaginatedPost(BaseModel):
    page: int
    per_page: int
    total: int
    total_pages: int
    has_prev: bool
    has_next: bool
    order_by: Literal['id','title']
    direction: Literal['asc','desc']
    search: Optional[str] = None
    items: List[PostPublic]