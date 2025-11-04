from pydantic import BaseModel, field_serializer
from datetime import datetime
from uuid import uuid4


class Game(BaseModel):
    id: str = str(uuid4()) 
    nome: str
    data_lancamento: datetime
    data_update: datetime | None = None

    @field_serializer("data_lancamento")
    def serialize_dt(self, dt: datetime, _info):
        return dt.strftime("%d-%m-%Y %H:%M:%S")
    
    @field_serializer("data_update")
    def serialize_du(self, du: datetime | None, _info):
        if not du:
            return "null"
        return du.strftime("%d-%m-%Y %H:%M:%S")


class GameSchema(BaseModel):
    nome: str
    data_lancamento: datetime


class GameUpdateSchema(BaseModel):
    nome: str | None = None
    data_lancamento: datetime | None = None
    data_update: datetime | None = None