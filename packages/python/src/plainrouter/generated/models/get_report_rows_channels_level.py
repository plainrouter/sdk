from enum import Enum


class GetReportRowsChannelsLevel(str, Enum):
    AD_ID = "ad_id"
    AD_SET_ID = "ad_set_id"
    CAMPAIGN_ID = "campaign_id"
    PLATFORM = "platform"
    UTM_CAMPAIGN = "utm_campaign"
    UTM_MEDIUM = "utm_medium"
    UTM_SOURCE = "utm_source"

    def __str__(self) -> str:
        return str(self.value)
