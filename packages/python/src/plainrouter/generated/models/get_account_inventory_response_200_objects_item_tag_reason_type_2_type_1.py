from enum import Enum


class GetAccountInventoryResponse200ObjectsItemTagReasonType2Type1(str, Enum):
    CATALOG = "catalog"
    DYNAMIC_CREATIVE = "dynamic_creative"
    NO_WEBSITE_LINK = "no_website_link"
    UNREADABLE = "unreadable"

    def __str__(self) -> str:
        return str(self.value)
