import enum
from dataclasses import dataclass, field
from datetime import date, timedelta
from decimal import Decimal
from uuid import UUID, uuid4

from domain.errors import InvalidInvoice

class InvoiceStatus(enum.StrEnum):
    ISSUED = 'issued'
    PAID = 'paid'
    VOID = 'void'

PAYMENT_TERM_DAYS = 14

@dataclass
class Invoice:
    account_id: UUID
    amount: Decimal
    currency: str
    number: str
    status: InvoiceStatus
    issued_on: date
    due_on: date
    id: UUID = field(default_factory=uuid4)

    @classmethod
    def issue(cls, account_id: UUID, amount: Decimal, currency: str) -> 'Invoice':
        if amount <= 0:
            raise InvalidInvoice('Invoice amount must be positive')
        invoice_id = uuid4()
        issued_on = date.today()
        return cls(
            id=invoice_id,
            account_id=account_id,
            amount=amount,
            currency=currency.upper(),
            number=cls._build_number(invoice_id, issued_on),
            status=InvoiceStatus.ISSUED,
            issued_on=issued_on,
            due_on=issued_on + timedelta(days=PAYMENT_TERM_DAYS),
        )

    @staticmethod
    def _build_number(invoice_id: UUID, issued_on: date) -> str:
        return f'INV-{issued_on:%Y%m}-{invoice_id.hex[:8].upper()}'