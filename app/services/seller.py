from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.utils import generate_access_token

from ..apis.schemas.seller import SellerCreate
from ..core.password import (
    hash_password,
    verify_password,
)
from ..database.models import Seller


class SellerService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def add(self, create_seller: SellerCreate) -> Seller:
        result = await self.session.execute(
            select(Seller).where(Seller.email == create_seller.email)
        )
        existing_user = result.scalar()

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="user with that email already exist.",
            )

        new_seller = Seller(
            **create_seller.model_dump(exclude=["password"]),
            password_hash=hash_password(create_seller.password),
        )

        self.session.add(new_seller)
        await self.session.commit()
        await self.session.refresh(new_seller)

        return new_seller

    async def login(self, email, password) -> str:
        result = await self.session.execute(select(Seller).where(Seller.email == email))
        seller = result.scalar()

        if seller is None or not verify_password(password, seller.password_hash):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="seller email or password incorrect",
            )
        token = generate_access_token(
            data={
                "user": {
                    "name": seller.name,
                    "id": seller.id,
                }
            }
        )

        return token
