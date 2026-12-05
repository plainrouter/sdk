from enum import Enum


class VerifyAuditEventsResponse200VerificationLegacyClassification(str, Enum):
    V1_NON_RECOMPUTABLE = "v1_non_recomputable"

    def __str__(self) -> str:
        return str(self.value)
