from enum import Enum


class ActionDryRunReadDryRunActionsItemType1Type(str, Enum):
    ADJUST_BUDGET = "adjust_budget"
    CREATE_AD = "create_ad"
    CREATE_AD_SET = "create_ad_set"
    CREATE_CAMPAIGN = "create_campaign"
    DECREASE_BUDGET = "decrease_budget"
    DUPLICATE_ADSET = "duplicate_adset"
    DUPLICATE_AD_SET_TREE = "duplicate_ad_set_tree"
    DUPLICATE_AD_WITH_CREATIVE = "duplicate_ad_with_creative"
    DUPLICATE_AD_WITH_CREATIVE_V2 = "duplicate_ad_with_creative_v2"
    DUPLICATE_CAMPAIGN_TREE = "duplicate_campaign_tree"
    INCREASE_BUDGET = "increase_budget"
    PAUSE = "pause"
    REPLACE_CREATIVE = "replace_creative"
    RESUME = "resume"
    ROLLBACK = "rollback"
    SET_STATUS = "set_status"
    SHIFT_SPEND = "shift_spend"
    UPLOAD_ASSET = "upload_asset"

    def __str__(self) -> str:
        return str(self.value)
