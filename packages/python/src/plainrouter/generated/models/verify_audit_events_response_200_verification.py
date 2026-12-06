from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.verify_audit_events_response_200_verification_checkpoint import (
        VerifyAuditEventsResponse200VerificationCheckpoint,
    )
    from ..models.verify_audit_events_response_200_verification_legacy import (
        VerifyAuditEventsResponse200VerificationLegacy,
    )
    from ..models.verify_audit_events_response_200_verification_v2 import VerifyAuditEventsResponse200VerificationV2


T = TypeVar("T", bound="VerifyAuditEventsResponse200Verification")


@_attrs_define
class VerifyAuditEventsResponse200Verification:
    """
    Attributes:
        legacy (VerifyAuditEventsResponse200VerificationLegacy):
        v2 (VerifyAuditEventsResponse200VerificationV2):
        checkpoint (VerifyAuditEventsResponse200VerificationCheckpoint):
        issues (list[str]):
    """

    legacy: VerifyAuditEventsResponse200VerificationLegacy
    v2: VerifyAuditEventsResponse200VerificationV2
    checkpoint: VerifyAuditEventsResponse200VerificationCheckpoint
    issues: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        legacy = self.legacy.to_dict()

        v2 = self.v2.to_dict()

        checkpoint = self.checkpoint.to_dict()

        issues = self.issues

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "legacy": legacy,
                "v2": v2,
                "checkpoint": checkpoint,
                "issues": issues,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verify_audit_events_response_200_verification_checkpoint import (
            VerifyAuditEventsResponse200VerificationCheckpoint,
        )
        from ..models.verify_audit_events_response_200_verification_legacy import (
            VerifyAuditEventsResponse200VerificationLegacy,
        )
        from ..models.verify_audit_events_response_200_verification_v2 import VerifyAuditEventsResponse200VerificationV2

        d = dict(src_dict)
        legacy = VerifyAuditEventsResponse200VerificationLegacy.from_dict(d.pop("legacy"))

        v2 = VerifyAuditEventsResponse200VerificationV2.from_dict(d.pop("v2"))

        checkpoint = VerifyAuditEventsResponse200VerificationCheckpoint.from_dict(d.pop("checkpoint"))

        issues = cast(list[str], d.pop("issues"))

        verify_audit_events_response_200_verification = cls(
            legacy=legacy,
            v2=v2,
            checkpoint=checkpoint,
            issues=issues,
        )

        verify_audit_events_response_200_verification.additional_properties = d
        return verify_audit_events_response_200_verification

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
