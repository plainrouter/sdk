from enum import Enum


class ActionProposalInputActionsItemType4Type(str, Enum):
    CREATE_CAMPAIGN = "create_campaign"

    def __str__(self) -> str:
        return str(self.value)
