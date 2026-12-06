from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetMonthlyStatementsResponse200StatementsItemCoverageCountedRecord")


@_attrs_define
class GetMonthlyStatementsResponse200StatementsItemCoverageCountedRecord:
    """
    Attributes:
        started_at (None | str):
        covers (str):
        note (str):
    """

    started_at: None | str
    covers: str
    note: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        started_at: None | str
        started_at = self.started_at

        covers = self.covers

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "started_at": started_at,
                "covers": covers,
                "note": note,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_started_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        started_at = _parse_started_at(d.pop("started_at"))

        covers = d.pop("covers")

        note = d.pop("note")

        get_monthly_statements_response_200_statements_item_coverage_counted_record = cls(
            started_at=started_at,
            covers=covers,
            note=note,
        )

        get_monthly_statements_response_200_statements_item_coverage_counted_record.additional_properties = d
        return get_monthly_statements_response_200_statements_item_coverage_counted_record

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
