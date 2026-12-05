from enum import IntEnum


class GetConversionJourneysLookback(IntEnum):
    VALUE_7 = 7
    VALUE_30 = 30
    VALUE_60 = 60
    VALUE_90 = 90

    def __str__(self) -> str:
        return str(self.value)
