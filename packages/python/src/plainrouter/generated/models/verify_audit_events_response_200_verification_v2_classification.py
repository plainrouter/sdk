from enum import Enum


class VerifyAuditEventsResponse200VerificationV2Classification(str, Enum):
    V2_RECOMPUTABLE = "v2_recomputable"

    def __str__(self) -> str:
        return str(self.value)
