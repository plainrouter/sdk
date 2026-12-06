from enum import Enum


class GetAccountInventoryResponse200ObjectsItemTagStateType2Type1(str, Enum):
    CANNOT_TAG = "cannot_tag"
    PARTLY_TAGGED = "partly_tagged"
    TAGGED = "tagged"
    UNTAGGED = "untagged"

    def __str__(self) -> str:
        return str(self.value)
