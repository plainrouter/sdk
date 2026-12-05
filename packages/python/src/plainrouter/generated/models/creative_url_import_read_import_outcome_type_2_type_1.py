from enum import Enum


class CreativeUrlImportReadImportOutcomeType2Type1(str, Enum):
    CREATED = "created"
    DUPLICATE = "duplicate"

    def __str__(self) -> str:
        return str(self.value)
