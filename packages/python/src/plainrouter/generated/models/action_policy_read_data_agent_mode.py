from enum import Enum


class ActionPolicyReadDataAgentMode(str, Enum):
    ASK = "ask"
    AUTO = "auto"
    FULL = "full"

    def __str__(self) -> str:
        return str(self.value)
