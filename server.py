from contextlib import asynccontextmanager

from fastapi import FastAPI
from rich import panel, print

from app.database.session import create_table


@asynccontextmanager
async def lifespan_handler(app: FastAPI):
    print(panel.Panel("...Server Started...", border_style="green"))
    await create_table()

    yield
    print(panel.Panel("...Server Stopped...", border_style="red"))
