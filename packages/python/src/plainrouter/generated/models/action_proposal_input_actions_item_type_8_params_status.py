from enum import Enum


class ActionProposalInputActionsItemType8ParamsStatus(str, Enum):
    PAUSED = "paused"

    def __str__(self) -> str:
        return str(self.value)
