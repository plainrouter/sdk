from enum import Enum


class GetConversionJourneysModel(str, Enum):
    FIRST = "first"
    LAST = "last"
    LINEAR = "linear"
    POSITION_BASED = "position_based"

    def __str__(self) -> str:
        return str(self.value)
