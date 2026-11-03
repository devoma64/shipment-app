from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from app.apis.dependencies import SellerServiceDepend, SessionDepends
from app.apis.schemas.seller import SellerCreate, SellerRead
from app.database.models import Seller

from ...core.security import oauth2_scheme
from ...utilities.access_token import decode_access_token

router = APIRouter(prefix="/seller", tags=["Seller"])


@router.post("/signup", response_model=SellerRead)
async def register_seller(seller: SellerCreate, service: SellerServiceDepend) -> Seller:
    return await service.add(seller)


@router.post("/login")
async def login_seller(
    request_form: Annotated[OAuth2PasswordRequestForm, Depends()],
    service: SellerServiceDepend,
):
    token = await service.login(request_form.username, request_form.password)

    return {
        "access_token": token,
        "type": "jwt",
    }


@router.get("/dashboard")
async def get_dashboard(
    token: Annotated[str, Depends(oauth2_scheme)], session: SessionDepends
) -> Seller:
    data = decode_access_token(token)

    if data is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid access token"
        )

    seller = await session.get(Seller, data["user"]["id"])

    return seller
