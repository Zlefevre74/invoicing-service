from uuid import UUID

import sqlalchemy as sa
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.dialects.postgresql import insert as pg_insert

from adapters.outbound import mapper
from adapters.outbound.orm import invoices
from domain.invoice import Invoice

class PostgresInvoiceRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add(self, invoice: Invoice) -> bool:
        stmt = (
            pg_insert(invoices)
            .values(**mapper.to_row(invoice))
            .on_conflict_do_nothing(index_elements=['number'])
            .returning(invoices.c.id)
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none() is not None

    async def get(self, invoice_id: UUID) -> Invoice | None:
        result = await self.session.execute(sa.select(invoices).where(invoices.c.id == invoice_id))
        row = result.one_or_none()
        return mapper.to_domain(row) if row is not None else None