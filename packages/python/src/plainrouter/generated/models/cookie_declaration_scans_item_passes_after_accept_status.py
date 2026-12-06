from enum import Enum


class CookieDeclarationScansItemPassesAfterAcceptStatus(str, Enum):
    COMPLETE = "complete"
    FAILED = "failed"
    NOT_RUN = "not_run"
    PARTIAL = "partial"

    def __str__(self) -> str:
        return str(self.value)
