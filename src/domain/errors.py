class DomainError(Exception):
    """Base class for all domain exceptions"""

class NotFound(DomainError):
    pass

class AlreadyExists(DomainError):
    pass

class InvalidInvoice(DomainError):
    pass