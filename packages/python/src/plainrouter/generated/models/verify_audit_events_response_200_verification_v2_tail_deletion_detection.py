from enum import Enum


class VerifyAuditEventsResponse200VerificationV2TailDeletionDetection(str, Enum):
    NOT_EXTERNALLY_ANCHORED = "not_externally_anchored"

    def __str__(self) -> str:
        return str(self.value)
