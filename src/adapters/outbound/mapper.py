from typing import Any
from sqlalchemy import Row

from domain.invoice import Invoice, InvoiceStatus

def to_row(invoice: Invoice) -> dict[str, Any]:
    return {
        "id": invoice.id,
        "account_id": invoice.account_id,
        "number": invoice.number,
        "amount": invoice.amount,
        "currency": invoice.currency,
        "status": invoice.status,
        "issued_on": invoice.issued_on,
        "due_on": invoice.due_on,
    }

def to_domain(row: Row[Any]) -> Invoice:
    return Invoice(
        id=row.id,
        account_id=row.account_id,
        number=row.number,
        amount=row.amount,
        currency=row.currency,
        status=InvoiceStatus(row.status),
        issued_on=row.issued_on,
        due_on=row.due_on,
    )