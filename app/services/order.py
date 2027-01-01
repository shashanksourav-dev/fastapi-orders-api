import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Order
from app.schemas.order import OrderCreate, OrderUpdate
from app.services import BaseService


class OrderService(BaseService):
    async def list_orders(self, limit: int = 50, offset: int = 0) -> list[Order]:
        stmt = select(Order).order_by(Order.created_at.desc()).limit(limit).offset(offset)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def get_order(self, order_id: uuid.UUID) -> Order | None:
        return await self.db.get(Order, order_id)

    async def create_order(self, payload: OrderCreate) -> Order:
        order = Order(
            order_number=payload.order_number,
            customer_name=payload.customer_name,
            customer_email=str(payload.customer_email),
            status=payload.status,
            total_amount=payload.total_amount,
            quantity=payload.quantity,
            order_metadata=payload.metadata,
            tags=payload.tags,
        )
        self.db.add(order)
        await self.db.commit()
        await self.db.refresh(order)
        return order

    async def update_order(self, order: Order, payload: OrderUpdate) -> Order:
        data = payload.model_dump(exclude_unset=True)
        if "metadata" in data:
            order.order_metadata = data.pop("metadata") or {}
        if "customer_email" in data and data["customer_email"] is not None:
            data["customer_email"] = str(data["customer_email"])
        for field, value in data.items():
            setattr(order, field, value)

        await self.db.commit()
        await self.db.refresh(order)
        return order

    async def delete_order(self, order: Order) -> None:
        await self.db.delete(order)
        await self.db.commit()


def get_order_service(db: AsyncSession) -> OrderService:
    return OrderService(db)