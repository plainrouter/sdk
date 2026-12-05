from enum import Enum


class CookieDeclarationItemSource(str, Enum):
    PLAINROUTER = "plainrouter"
    SCAN = "scan"

    def __str__(self) -> str:
        return str(self.value)
