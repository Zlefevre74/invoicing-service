from typing import Protocol
from uuid import UUID

from domain.invoice import Invoice

class InvoiceRepository(Protocol):
    async def add(self, invoice: Invoice) -> bool: ...
    async def get(self, invoice_id: UUID) -> Invoice | None: ...