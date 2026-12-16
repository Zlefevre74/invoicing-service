import enum

import sqlalchemy as sa

from domain.invoice import InvoiceStatus

def _values(e:type[enum.Enum]) -> list[str]:
    return [m.value for m in e]

metadata = sa.MetaData()

invoices = sa.Table(
    "invoices",
    metadata,
    sa.Column("id", sa.Uuid, primary_key=True),
    sa.Column("account_id", sa.Uuid, nullable=False),
    sa.Column("number", sa.String, nullable=False, unique=True),
    sa.Column("amount", sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column("currency", sa.String(3), nullable=False),
    sa.Column("status", sa.Enum(InvoiceStatus, name="invoice_status", values_callable=_values), nullable=False),
    sa.Column("issued_on", sa.Date(), nullable=False),
    sa.Column("due_on", sa.Date(), nullable=False),
)