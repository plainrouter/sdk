from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_attribution_record_response_200_arrivals import GetAttributionRecordResponse200Arrivals
    from ..models.get_attribution_record_response_200_audit_events import GetAttributionRecordResponse200AuditEvents
    from ..models.get_attribution_record_response_200_audit_verification import (
        GetAttributionRecordResponse200AuditVerification,
    )
    from ..models.get_attribution_record_response_200_cac_by_channel import GetAttributionRecordResponse200CacByChannel
    from ..models.get_attribution_record_response_200_conversion_journeys import (
        GetAttributionRecordResponse200ConversionJourneys,
    )
    from ..models.get_attribution_record_response_200_manifest import GetAttributionRecordResponse200Manifest
    from ..models.get_attribution_record_response_200_meta import GetAttributionRecordResponse200Meta
    from ..models.get_attribution_record_response_200_monthly_statements import (
        GetAttributionRecordResponse200MonthlyStatements,
    )
    from ..models.get_attribution_record_response_200_receipts import GetAttributionRecordResponse200Receipts


T = TypeVar("T", bound="GetAttributionRecordResponse200")


@_attrs_define
class GetAttributionRecordResponse200:
    """
    Attributes:
        manifest (GetAttributionRecordResponse200Manifest):
        monthly_statements (GetAttributionRecordResponse200MonthlyStatements): The monthly statements read for the
            months the range touches, with limit 24.
        arrivals (GetAttributionRecordResponse200Arrivals): The arrivals comparison read. That read keeps fixed trailing
            windows, so window names the one used: the shortest that reaches the first day, or the longest this workspace
            may read.
        conversion_journeys (GetAttributionRecordResponse200ConversionJourneys): The conversion journeys read for the
            range and all three conversion kinds, with every journey instead of one page.
        cac_by_channel (GetAttributionRecordResponse200CacByChannel): reads holds the CAC by channel read for the range,
            once for each conversion kind: subscribed, trial_started, purchase.
        meta (GetAttributionRecordResponse200Meta): windows holds the inventory metrics read with changes and revisions,
            seven account-local days at a time, for the one advertising account the key may read; otherwise
            unavailable_reason says why. Change rows name the people who made them, as that read does.
        receipts (GetAttributionRecordResponse200Receipts): Receipts created in the range for the same account, each
            with the decision receipt read of its action, or null before one is issued.
        audit_events (GetAttributionRecordResponse200AuditEvents): The audit export read for the range, redacted as that
            read is, with every event instead of one page.
        audit_verification (GetAttributionRecordResponse200AuditVerification): The audit verify read for the whole
            stored chain.
    """

    manifest: GetAttributionRecordResponse200Manifest
    monthly_statements: GetAttributionRecordResponse200MonthlyStatements
    arrivals: GetAttributionRecordResponse200Arrivals
    conversion_journeys: GetAttributionRecordResponse200ConversionJourneys
    cac_by_channel: GetAttributionRecordResponse200CacByChannel
    meta: GetAttributionRecordResponse200Meta
    receipts: GetAttributionRecordResponse200Receipts
    audit_events: GetAttributionRecordResponse200AuditEvents
    audit_verification: GetAttributionRecordResponse200AuditVerification
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        manifest = self.manifest.to_dict()

        monthly_statements = self.monthly_statements.to_dict()

        arrivals = self.arrivals.to_dict()

        conversion_journeys = self.conversion_journeys.to_dict()

        cac_by_channel = self.cac_by_channel.to_dict()

        meta = self.meta.to_dict()

        receipts = self.receipts.to_dict()

        audit_events = self.audit_events.to_dict()

        audit_verification = self.audit_verification.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "manifest": manifest,
                "monthly_statements": monthly_statements,
                "arrivals": arrivals,
                "conversion_journeys": conversion_journeys,
                "cac_by_channel": cac_by_channel,
                "meta": meta,
                "receipts": receipts,
                "audit_events": audit_events,
                "audit_verification": audit_verification,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_attribution_record_response_200_arrivals import GetAttributionRecordResponse200Arrivals
        from ..models.get_attribution_record_response_200_audit_events import GetAttributionRecordResponse200AuditEvents
        from ..models.get_attribution_record_response_200_audit_verification import (
            GetAttributionRecordResponse200AuditVerification,
        )
        from ..models.get_attribution_record_response_200_cac_by_channel import (
            GetAttributionRecordResponse200CacByChannel,
        )
        from ..models.get_attribution_record_response_200_conversion_journeys import (
            GetAttributionRecordResponse200ConversionJourneys,
        )
        from ..models.get_attribution_record_response_200_manifest import GetAttributionRecordResponse200Manifest
        from ..models.get_attribution_record_response_200_meta import GetAttributionRecordResponse200Meta
        from ..models.get_attribution_record_response_200_monthly_statements import (
            GetAttributionRecordResponse200MonthlyStatements,
        )
        from ..models.get_attribution_record_response_200_receipts import GetAttributionRecordResponse200Receipts

        d = dict(src_dict)
        manifest = GetAttributionRecordResponse200Manifest.from_dict(d.pop("manifest"))

        monthly_statements = GetAttributionRecordResponse200MonthlyStatements.from_dict(d.pop("monthly_statements"))

        arrivals = GetAttributionRecordResponse200Arrivals.from_dict(d.pop("arrivals"))

        conversion_journeys = GetAttributionRecordResponse200ConversionJourneys.from_dict(d.pop("conversion_journeys"))

        cac_by_channel = GetAttributionRecordResponse200CacByChannel.from_dict(d.pop("cac_by_channel"))

        meta = GetAttributionRecordResponse200Meta.from_dict(d.pop("meta"))

        receipts = GetAttributionRecordResponse200Receipts.from_dict(d.pop("receipts"))

        audit_events = GetAttributionRecordResponse200AuditEvents.from_dict(d.pop("audit_events"))

        audit_verification = GetAttributionRecordResponse200AuditVerification.from_dict(d.pop("audit_verification"))

        get_attribution_record_response_200 = cls(
            manifest=manifest,
            monthly_statements=monthly_statements,
            arrivals=arrivals,
            conversion_journeys=conversion_journeys,
            cac_by_channel=cac_by_channel,
            meta=meta,
            receipts=receipts,
            audit_events=audit_events,
            audit_verification=audit_verification,
        )

        get_attribution_record_response_200.additional_properties = d
        return get_attribution_record_response_200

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
