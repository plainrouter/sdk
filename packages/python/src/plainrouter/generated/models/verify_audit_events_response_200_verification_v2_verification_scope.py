from enum import Enum


class VerifyAuditEventsResponse200VerificationV2VerificationScope(str, Enum):
    CURRENT_DATABASE_SNAPSHOT = "current_database_snapshot"

    def __str__(self) -> str:
        return str(self.value)
