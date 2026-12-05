from enum import Enum


class GetConversionJourneysConversionKindsItem(str, Enum):
    PURCHASE = "purchase"
    SUBSCRIBED = "subscribed"
    TRIAL_STARTED = "trial_started"

    def __str__(self) -> str:
        return str(self.value)
