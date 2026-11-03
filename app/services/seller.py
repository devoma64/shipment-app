from datetime import datetime, timedelta
from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..apis.schemas.seller import SellerCreate
from ..config import security_settings
from ..database.models import Seller
from ..utilities.password import hash_password, verify_password
from ..utilities.access_token import generate_access_token


class SellerService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def add(self, create_seller: SellerCreate) -> Seller:
        result = await self.session.execute(
            select(Seller).where(Seller.email == create_seller.email)  # type: ignore
        )
        existing_user = result.scalar()

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="user with that email already exist.",
            )

        new_seller = Seller(
            **create_seller.model_dump(exclude=["password"]),  # type: ignore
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
            data={"user": {"name": seller.name, "id": seller.id}}
        )

        return token
