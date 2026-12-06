from enum import Enum


class CookieDeclarationItemType(str, Enum):
    COOKIE = "cookie"
    LOCAL_STORAGE = "local_storage"
    SESSION_STORAGE = "session_storage"

    def __str__(self) -> str:
        return str(self.value)
