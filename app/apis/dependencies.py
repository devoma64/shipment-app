from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_session
from app.services.seller import SellerService
from app.services.shipment import ShipmentService

SessionDepends = Annotated[AsyncSession, Depends(get_session)]


def get_shipment_service(session: SessionDepends):
    return ShipmentService(session)


def get_seller_service(session: SessionDepends):
    return SellerService(session)


ServiceDep = Annotated[ShipmentService, Depends(get_shipment_service)]


SellerServiceDepend = Annotated[SellerService, Depends(get_seller_service)]
