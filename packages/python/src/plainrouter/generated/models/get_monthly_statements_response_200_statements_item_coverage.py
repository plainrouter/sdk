from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_monthly_statements_response_200_statements_item_coverage_counted_record import (
        GetMonthlyStatementsResponse200StatementsItemCoverageCountedRecord,
    )
    from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0 import (
        GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0,
    )
    from ..models.get_monthly_statements_response_200_statements_item_coverage_record_starts import (
        GetMonthlyStatementsResponse200StatementsItemCoverageRecordStarts,
    )


T = TypeVar("T", bound="GetMonthlyStatementsResponse200StatementsItemCoverage")


@_attrs_define
class GetMonthlyStatementsResponse200StatementsItemCoverage:
    """
    Attributes:
        kept_from (str):
        timezone (str):
        record_starts (GetMonthlyStatementsResponse200StatementsItemCoverageRecordStarts):
        meta (GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0 | None):
        meta_reason (None | str):
        not_recorded (list[str]):
        note (str):
        counted_record (GetMonthlyStatementsResponse200StatementsItemCoverageCountedRecord):
    """

    kept_from: str
    timezone: str
    record_starts: GetMonthlyStatementsResponse200StatementsItemCoverageRecordStarts
    meta: GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0 | None
    meta_reason: None | str
    not_recorded: list[str]
    note: str
    counted_record: GetMonthlyStatementsResponse200StatementsItemCoverageCountedRecord
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0 import (
            GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0,
        )

        kept_from = self.kept_from

        timezone = self.timezone

        record_starts = self.record_starts.to_dict()

        meta: dict[str, Any] | None
        if isinstance(self.meta, GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0):
            meta = self.meta.to_dict()
        else:
            meta = self.meta

        meta_reason: None | str
        meta_reason = self.meta_reason

        not_recorded = self.not_recorded

        note = self.note

        counted_record = self.counted_record.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kept_from": kept_from,
                "timezone": timezone,
                "record_starts": record_starts,
                "meta": meta,
                "meta_reason": meta_reason,
                "not_recorded": not_recorded,
                "note": note,
                "counted_record": counted_record,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_monthly_statements_response_200_statements_item_coverage_counted_record import (
            GetMonthlyStatementsResponse200StatementsItemCoverageCountedRecord,
        )
        from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0 import (
            GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0,
        )
        from ..models.get_monthly_statements_response_200_statements_item_coverage_record_starts import (
            GetMonthlyStatementsResponse200StatementsItemCoverageRecordStarts,
        )

        d = dict(src_dict)
        kept_from = d.pop("kept_from")

        timezone = d.pop("timezone")

        record_starts = GetMonthlyStatementsResponse200StatementsItemCoverageRecordStarts.from_dict(
            d.pop("record_starts")
        )

        def _parse_meta(data: object) -> GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                meta_type_0 = GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0.from_dict(data)

                return meta_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0 | None, data)

        meta = _parse_meta(d.pop("meta"))

        def _parse_meta_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_reason = _parse_meta_reason(d.pop("meta_reason"))

        not_recorded = cast(list[str], d.pop("not_recorded"))

        note = d.pop("note")

        counted_record = GetMonthlyStatementsResponse200StatementsItemCoverageCountedRecord.from_dict(
            d.pop("counted_record")
        )

        get_monthly_statements_response_200_statements_item_coverage = cls(
            kept_from=kept_from,
            timezone=timezone,
            record_starts=record_starts,
            meta=meta,
            meta_reason=meta_reason,
            not_recorded=not_recorded,
            note=note,
            counted_record=counted_record,
        )

        get_monthly_statements_response_200_statements_item_coverage.additional_properties = d
        return get_monthly_statements_response_200_statements_item_coverage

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
