from pydantic import BaseModel


class Travel(BaseModel):
    id: int
    name: str
    done: bool = False
    tags: str | None = None
