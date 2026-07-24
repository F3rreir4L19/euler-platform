
class TenantContextError(RuntimeError):
    """Base error for invalid or unavailable tenant context."""


class InvalidWorkerEnvelope(TenantContextError):
    """The asynchronous tenant envelope is absent, invalid, expired, or revoked."""
