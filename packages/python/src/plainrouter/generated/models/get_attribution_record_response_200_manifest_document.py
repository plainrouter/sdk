from enum import Enum


class GetAttributionRecordResponse200ManifestDocument(str, Enum):
    PLAINROUTER_ATTRIBUTION_RECORD = "plainrouter-attribution-record"

    def __str__(self) -> str:
        return str(self.value)
