from enum import Enum


class LauncherUnavailableErrorCode(str, Enum):
    LAUNCHER_UNAVAILABLE = "launcher_unavailable"

    def __str__(self) -> str:
        return str(self.value)
