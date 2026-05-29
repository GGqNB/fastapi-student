from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.database import get_async_session
from src.models.ticket import Ticket
from src.schemas.ticket import TicketSchema

router = APIRouter(
    prefix="/tickets",
    tags=["Tickets"],
)


@router.get("/", response_model=List[TicketSchema])
async def get_tickets(
    session: AsyncSession = Depends(get_async_session),
):
    query = select(Ticket)

    result = await session.execute(query)

    tickets = result.scalars().all()

    return tickets
