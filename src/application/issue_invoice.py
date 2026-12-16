from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID

from domain.invoice import Invoice
from domain.ports import InvoiceRepository
from domain.errors import AlreadyExists

@dataclass(frozen=True)
class IssueInvoiceCommand:
    account_id: UUID
    amount: Decimal
    currency: str

class IssueInvoice:
    def __init__(self, repo: InvoiceRepository) -> None:
        self.repo = repo

    async def execute(self, command: IssueInvoiceCommand) -> Invoice:
        invoice = Invoice.issue(
            account_id=command.account_id,
            amount=command.amount,
            currency=command.currency
        )
        if not await self.repo.add(invoice):
            raise AlreadyExists(f'Invoice {invoice.number} already exists')
        return invoice