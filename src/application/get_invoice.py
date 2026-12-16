from uuid import UUID

from domain.errors import NotFound
from domain.invoice import Invoice
from domain.ports import InvoiceRepository

class GetInvoice:
    def __init__(self, repo: InvoiceRepository) -> None:
        self.repo = repo

    async def execute(self, invoice_id: UUID) -> Invoice:
        invoice = await self.repo.get(invoice_id)
        if invoice is None:
            raise NotFound(f'Invoice {invoice_id} not found')
        return invoice