from fastapi import APIRouter, HTTPException, status

from ...database.models import Shipment
from ..dependencies import ServiceDep, sellerDepends
from ..schemas.shipment import ShipmentCreate, ShipmentRead, ShipmentUpdate

router = APIRouter(prefix="/shipment", tags=["Shipment"])


@router.get("/", response_model=ShipmentRead)
async def get_shipment(id: int, service: ServiceDep):
    shipment = await service.get(id)
    if shipment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Shipment not found."
        )
    return shipment


@router.post("/")
async def create_shipment(
    oauth: sellerDepends, shipment: ShipmentCreate, service: ServiceDep
) -> Shipment:
    return await service.add(shipment)


@router.patch("/", response_model=ShipmentRead)
async def update_shipment(
    id: int, shipment_update: ShipmentUpdate, service: ServiceDep
):

    update = shipment_update.model_dump(exclude_none=True)

    if not update:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No data provided for update",
        )

    shipment = await service.update(id, update)
    return shipment


@router.delete("/")
async def delete_shipment(id: int, service: ServiceDep):
    await service.delete(id)
    return {"message": f"Shipment with {id} deleted"}
