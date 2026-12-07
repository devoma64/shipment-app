from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference

from app.apis.router import master_router
from server import lifespan_handler

app = FastAPI(lifespan=lifespan_handler)

app.include_router(master_router)


@app.get("/apis_docs", include_in_schema=False)
async def get_api_docs():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url, title="SHIPMENT API DOCUMENTATION..."
    )
