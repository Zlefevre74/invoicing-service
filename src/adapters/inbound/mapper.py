from adapters.inbound.schemas import IssueInvoiceRequest, InvoiceResponse
from application.issue_invoice import IssueInvoiceCommand
from domain.invoice import Invoice

def to_command(payload: IssueInvoiceRequest) -> IssueInvoiceCommand:
    return IssueInvoiceCommand(
        account_id=payload.account_id,
        amount=payload.amount,
        currency=payload.currency,
    )

def to_response(invoice: Invoice) -> InvoiceResponse:
    return InvoiceResponse(
        id=invoice.id,
        account_id=invoice.account_id,
        number=invoice.number,
        amount=invoice.amount,
        currency=invoice.currency,
        status=invoice.status,
        issued_on=invoice.issued_on,
        due_on=invoice.due_on,
    )