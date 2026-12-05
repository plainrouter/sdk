from enum import Enum


class CreativeUrlImportReadImportCreativeType0Type(str, Enum):
    IMAGE = "image"
    VIDEO = "video"

    def __str__(self) -> str:
        return str(self.value)
