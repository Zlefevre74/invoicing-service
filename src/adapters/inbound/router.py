from uuid import UUID
from typing import Annotated
from fastapi import APIRouter, Depends, status

from adapters.inbound import mapper
from adapters.inbound.schemas import InvoiceResponse, IssueInvoiceRequest
from application.get_invoice import GetInvoice
from application.issue_invoice import IssueInvoice
from dependencies import get_invoice_use_case, issue_invoice_use_case

router = APIRouter(prefix="/invoices", tags=["invoices"])

@router.post('/', response_model=InvoiceResponse, status_code=status.HTTP_201_CREATED)
async def create_invoice(
        payload: IssueInvoiceRequest,
        use_case: Annotated[IssueInvoice, Depends(issue_invoice_use_case)],
) -> InvoiceResponse:
    invoice = await use_case.execute(mapper.to_command(payload))
    return mapper.to_response(invoice)

@router.get('/{invoice_id}', response_model=InvoiceResponse)
async def get_invoice(
        invoice_id: UUID,
        use_case: Annotated[GetInvoice, Depends(get_invoice_use_case)],
) -> InvoiceResponse:
    invoice = await use_case.execute(invoice_id)
    return mapper.to_response(invoice)