from enum import Enum


class CookieDeclarationItemConsentPhase(str, Enum):
    AFTER_ACCEPT = "after_accept"
    BEFORE_CONSENT = "before_consent"
    WHEN_ALLOWED = "when_allowed"

    def __str__(self) -> str:
        return str(self.value)
