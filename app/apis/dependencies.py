from typing import Annotated

from fastapi import Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.models import Seller
from app.database.session import get_session
from app.services.seller import SellerService
from app.services.shipment import ShipmentService
from app.utilities.access_token import decode_access_token

from ..core.security import oauth2_scheme

SessionDepends = Annotated[AsyncSession, Depends(get_session)]


def get_access_token(token: Annotated[str, Depends(oauth2_scheme)]):
    data = decode_access_token(token)

    if data is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid access token"
        )
    return data


async def get_current_seller(
    token_data: Annotated[dict, Depends(get_access_token)], session: SessionDepends
):
    return await session.get(Seller, token_data["user"]["id"])


def get_shipment_service(session: SessionDepends):
    return ShipmentService(session)


def get_seller_service(session: SessionDepends):
    return SellerService(session)


# sellerDep

sellerDepends = Annotated[Seller, Depends(get_current_seller)]

# shipmentservice depends
ServiceDep = Annotated[ShipmentService, Depends(get_shipment_service)]

# sellerservice depends
SellerServiceDepend = Annotated[SellerService, Depends(get_seller_service)]
