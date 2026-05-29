from fastapi import FastAPI

from src.routers.ticket import router as ticket_router

app = FastAPI()

app.include_router(ticket_router)
