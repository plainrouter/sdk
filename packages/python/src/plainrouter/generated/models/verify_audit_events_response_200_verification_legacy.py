from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.verify_audit_events_response_200_verification_legacy_classification import (
    VerifyAuditEventsResponse200VerificationLegacyClassification,
)

T = TypeVar("T", bound="VerifyAuditEventsResponse200VerificationLegacy")


@_attrs_define
class VerifyAuditEventsResponse200VerificationLegacy:
    """
    Attributes:
        classification (VerifyAuditEventsResponse200VerificationLegacyClassification):
        row_count (int):
        first_sequence (int | None):
        last_sequence (int | None):
        predecessor_continuity (bool):
    """

    classification: VerifyAuditEventsResponse200VerificationLegacyClassification
    row_count: int
    first_sequence: int | None
    last_sequence: int | None
    predecessor_continuity: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        classification = self.classification.value

        row_count = self.row_count

        first_sequence: int | None
        first_sequence = self.first_sequence

        last_sequence: int | None
        last_sequence = self.last_sequence

        predecessor_continuity = self.predecessor_continuity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "classification": classification,
                "row_count": row_count,
                "first_sequence": first_sequence,
                "last_sequence": last_sequence,
                "predecessor_continuity": predecessor_continuity,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        classification = VerifyAuditEventsResponse200VerificationLegacyClassification(d.pop("classification"))

        row_count = d.pop("row_count")

        def _parse_first_sequence(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        first_sequence = _parse_first_sequence(d.pop("first_sequence"))

        def _parse_last_sequence(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        last_sequence = _parse_last_sequence(d.pop("last_sequence"))

        predecessor_continuity = d.pop("predecessor_continuity")

        verify_audit_events_response_200_verification_legacy = cls(
            classification=classification,
            row_count=row_count,
            first_sequence=first_sequence,
            last_sequence=last_sequence,
            predecessor_continuity=predecessor_continuity,
        )

        verify_audit_events_response_200_verification_legacy.additional_properties = d
        return verify_audit_events_response_200_verification_legacy

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
