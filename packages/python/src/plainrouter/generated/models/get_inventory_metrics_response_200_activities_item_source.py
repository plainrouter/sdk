from enum import Enum


class GetInventoryMetricsResponse200ActivitiesItemSource(str, Enum):
    ADS_MANAGER = "ads_manager"
    META = "meta"
    OUTSIDE_APP = "outside_app"
    PLAINROUTER = "plainrouter"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
