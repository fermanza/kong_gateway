from pydantic import BaseModel

class ColaRequest(BaseModel):
    cola: str

class ColorRequest(BaseModel):
    color: str

class SexoRequest(BaseModel):
    sexo: str