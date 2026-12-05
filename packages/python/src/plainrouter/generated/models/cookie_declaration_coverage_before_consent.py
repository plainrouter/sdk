from enum import Enum


class CookieDeclarationCoverageBeforeConsent(str, Enum):
    COMPLETE = "complete"
    INCOMPLETE = "incomplete"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
