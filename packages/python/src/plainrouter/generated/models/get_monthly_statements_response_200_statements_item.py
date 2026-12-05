from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_monthly_statements_response_200_statements_item_counted import (
        GetMonthlyStatementsResponse200StatementsItemCounted,
    )
    from ..models.get_monthly_statements_response_200_statements_item_coverage import (
        GetMonthlyStatementsResponse200StatementsItemCoverage,
    )
    from ..models.get_monthly_statements_response_200_statements_item_meta_type_0 import (
        GetMonthlyStatementsResponse200StatementsItemMetaType0,
    )


T = TypeVar("T", bound="GetMonthlyStatementsResponse200StatementsItem")


@_attrs_define
class GetMonthlyStatementsResponse200StatementsItem:
    """
    Attributes:
        month (str):
        version (int):
        timezone (str):
        frozen_at (str):
        definition_version (str):
        conversion_events (list[str]):
        counted (GetMonthlyStatementsResponse200StatementsItemCounted):
        meta (GetMonthlyStatementsResponse200StatementsItemMetaType0 | None):
        meta_note (None | str):
        meta_blanked_at (None | str):
        meta_blanked_reason (None | str):
        coverage (GetMonthlyStatementsResponse200StatementsItemCoverage):
        counted_hash (str):
        meta_hash (None | str):
    """

    month: str
    version: int
    timezone: str
    frozen_at: str
    definition_version: str
    conversion_events: list[str]
    counted: GetMonthlyStatementsResponse200StatementsItemCounted
    meta: GetMonthlyStatementsResponse200StatementsItemMetaType0 | None
    meta_note: None | str
    meta_blanked_at: None | str
    meta_blanked_reason: None | str
    coverage: GetMonthlyStatementsResponse200StatementsItemCoverage
    counted_hash: str
    meta_hash: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_monthly_statements_response_200_statements_item_meta_type_0 import (
            GetMonthlyStatementsResponse200StatementsItemMetaType0,
        )

        month = self.month

        version = self.version

        timezone = self.timezone

        frozen_at = self.frozen_at

        definition_version = self.definition_version

        conversion_events = self.conversion_events

        counted = self.counted.to_dict()

        meta: dict[str, Any] | None
        if isinstance(self.meta, GetMonthlyStatementsResponse200StatementsItemMetaType0):
            meta = self.meta.to_dict()
        else:
            meta = self.meta

        meta_note: None | str
        meta_note = self.meta_note

        meta_blanked_at: None | str
        meta_blanked_at = self.meta_blanked_at

        meta_blanked_reason: None | str
        meta_blanked_reason = self.meta_blanked_reason

        coverage = self.coverage.to_dict()

        counted_hash = self.counted_hash

        meta_hash: None | str
        meta_hash = self.meta_hash

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "month": month,
                "version": version,
                "timezone": timezone,
                "frozen_at": frozen_at,
                "definition_version": definition_version,
                "conversion_events": conversion_events,
                "counted": counted,
                "meta": meta,
                "meta_note": meta_note,
                "meta_blanked_at": meta_blanked_at,
                "meta_blanked_reason": meta_blanked_reason,
                "coverage": coverage,
                "counted_hash": counted_hash,
                "meta_hash": meta_hash,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_monthly_statements_response_200_statements_item_counted import (
            GetMonthlyStatementsResponse200StatementsItemCounted,
        )
        from ..models.get_monthly_statements_response_200_statements_item_coverage import (
            GetMonthlyStatementsResponse200StatementsItemCoverage,
        )
        from ..models.get_monthly_statements_response_200_statements_item_meta_type_0 import (
            GetMonthlyStatementsResponse200StatementsItemMetaType0,
        )

        d = dict(src_dict)
        month = d.pop("month")

        version = d.pop("version")

        timezone = d.pop("timezone")

        frozen_at = d.pop("frozen_at")

        definition_version = d.pop("definition_version")

        conversion_events = cast(list[str], d.pop("conversion_events"))

        counted = GetMonthlyStatementsResponse200StatementsItemCounted.from_dict(d.pop("counted"))

        def _parse_meta(data: object) -> GetMonthlyStatementsResponse200StatementsItemMetaType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                meta_type_0 = GetMonthlyStatementsResponse200StatementsItemMetaType0.from_dict(data)

                return meta_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetMonthlyStatementsResponse200StatementsItemMetaType0 | None, data)

        meta = _parse_meta(d.pop("meta"))

        def _parse_meta_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_note = _parse_meta_note(d.pop("meta_note"))

        def _parse_meta_blanked_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_blanked_at = _parse_meta_blanked_at(d.pop("meta_blanked_at"))

        def _parse_meta_blanked_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_blanked_reason = _parse_meta_blanked_reason(d.pop("meta_blanked_reason"))

        coverage = GetMonthlyStatementsResponse200StatementsItemCoverage.from_dict(d.pop("coverage"))

        counted_hash = d.pop("counted_hash")

        def _parse_meta_hash(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_hash = _parse_meta_hash(d.pop("meta_hash"))

        get_monthly_statements_response_200_statements_item = cls(
            month=month,
            version=version,
            timezone=timezone,
            frozen_at=frozen_at,
            definition_version=definition_version,
            conversion_events=conversion_events,
            counted=counted,
            meta=meta,
            meta_note=meta_note,
            meta_blanked_at=meta_blanked_at,
            meta_blanked_reason=meta_blanked_reason,
            coverage=coverage,
            counted_hash=counted_hash,
            meta_hash=meta_hash,
        )

        get_monthly_statements_response_200_statements_item.additional_properties = d
        return get_monthly_statements_response_200_statements_item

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
