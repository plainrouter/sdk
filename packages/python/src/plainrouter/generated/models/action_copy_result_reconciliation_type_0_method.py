from enum import Enum


class ActionCopyResultReconciliationType0Method(str, Enum):
    FROZEN_SUFFIX_SOURCE_TIME = "frozen_suffix_source_time"
    RETURNED_IDS = "returned_ids"

    def __str__(self) -> str:
        return str(self.value)
