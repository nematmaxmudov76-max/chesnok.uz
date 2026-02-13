from pydantic import BaseModel


class ProfessionInLine(BaseModel):
    id: int
    name: str
