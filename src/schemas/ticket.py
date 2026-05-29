from pydantic import BaseModel


class TicketSchema(BaseModel):
    id: int
    title: str
    description: str

    class Config:
        from_attributes = True
