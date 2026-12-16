from typing import AsyncGenerator, Callable, Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from adapters.outbound.db import get_session, get_read_session
from adapters.outbound.repository import PostgresInvoiceRepository
from application.get_invoice import GetInvoice
from application.issue_invoice import IssueInvoice

def use_case_dependency[T](
        use_case: type[T],
        session_dependency: Callable[[], AsyncGenerator[AsyncSession, None]],
) -> Callable[[AsyncSession], T]:
    def dependency(
            session: Annotated[AsyncSession, Depends(session_dependency)],

    ) -> T:
        return use_case(PostgresInvoiceRepository(session))
    return dependency

issue_invoice_use_case = use_case_dependency(IssueInvoice, get_session)
get_invoice_use_case = use_case_dependency(GetInvoice, get_read_session)