from datetime import date
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, Field

from domain.invoice import InvoiceStatus

class IssueInvoiceRequest(BaseModel):
    account_id: UUID
    amount: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    currency: str = Field(min_length=3, max_length=3)

class InvoiceResponse(BaseModel):
    id: UUID
    account_id: UUID
    number: str
    amount: Decimal
    currency: str
    status: InvoiceStatus
    issued_on: date
    due_on: date

class ErrorResponse(BaseModel):
    detail: str