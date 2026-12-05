from enum import Enum


class CookieDeclarationCoverageAfterAccept(str, Enum):
    COMPLETE = "complete"
    INCOMPLETE = "incomplete"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
