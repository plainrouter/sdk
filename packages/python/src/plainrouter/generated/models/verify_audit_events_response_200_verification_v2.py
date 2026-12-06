from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.verify_audit_events_response_200_verification_v2_classification import (
    VerifyAuditEventsResponse200VerificationV2Classification,
)
from ..models.verify_audit_events_response_200_verification_v2_tail_deletion_detection import (
    VerifyAuditEventsResponse200VerificationV2TailDeletionDetection,
)
from ..models.verify_audit_events_response_200_verification_v2_verification_scope import (
    VerifyAuditEventsResponse200VerificationV2VerificationScope,
)

T = TypeVar("T", bound="VerifyAuditEventsResponse200VerificationV2")


@_attrs_define
class VerifyAuditEventsResponse200VerificationV2:
    """
    Attributes:
        classification (VerifyAuditEventsResponse200VerificationV2Classification):
        row_count (int):
        cryptographically_recomputable (bool):
        verification_scope (VerifyAuditEventsResponse200VerificationV2VerificationScope):
        tail_deletion_detection (VerifyAuditEventsResponse200VerificationV2TailDeletionDetection):
    """

    classification: VerifyAuditEventsResponse200VerificationV2Classification
    row_count: int
    cryptographically_recomputable: bool
    verification_scope: VerifyAuditEventsResponse200VerificationV2VerificationScope
    tail_deletion_detection: VerifyAuditEventsResponse200VerificationV2TailDeletionDetection
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        classification = self.classification.value

        row_count = self.row_count

        cryptographically_recomputable = self.cryptographically_recomputable

        verification_scope = self.verification_scope.value

        tail_deletion_detection = self.tail_deletion_detection.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "classification": classification,
                "row_count": row_count,
                "cryptographically_recomputable": cryptographically_recomputable,
                "verification_scope": verification_scope,
                "tail_deletion_detection": tail_deletion_detection,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        classification = VerifyAuditEventsResponse200VerificationV2Classification(d.pop("classification"))

        row_count = d.pop("row_count")

        cryptographically_recomputable = d.pop("cryptographically_recomputable")

        verification_scope = VerifyAuditEventsResponse200VerificationV2VerificationScope(d.pop("verification_scope"))

        tail_deletion_detection = VerifyAuditEventsResponse200VerificationV2TailDeletionDetection(
            d.pop("tail_deletion_detection")
        )

        verify_audit_events_response_200_verification_v2 = cls(
            classification=classification,
            row_count=row_count,
            cryptographically_recomputable=cryptographically_recomputable,
            verification_scope=verification_scope,
            tail_deletion_detection=tail_deletion_detection,
        )

        verify_audit_events_response_200_verification_v2.additional_properties = d
        return verify_audit_events_response_200_verification_v2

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
