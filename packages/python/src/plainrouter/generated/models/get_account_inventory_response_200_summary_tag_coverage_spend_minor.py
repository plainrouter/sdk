from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetAccountInventoryResponse200SummaryTagCoverageSpendMinor")


@_attrs_define
class GetAccountInventoryResponse200SummaryTagCoverageSpendMinor:
    """Exact ISO currency minor-unit integer strings for every ad with metrics in the last seven complete account-local
    days, regardless of current status. A date is read only when coverage was checked at least ten minutes after its
    next local midnight; absent ad rows on read dates mean zero. Null when a date, amount or currency is unusable.
    Unchecked includes unmirrored ads and unrecognized stored tag states.

        Attributes:
            total (None | str):
            tagged (None | str):
            partly_tagged (None | str):
            untagged (None | str):
            cannot_tag (None | str):
            unchecked (None | str):
    """

    total: None | str
    tagged: None | str
    partly_tagged: None | str
    untagged: None | str
    cannot_tag: None | str
    unchecked: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total: None | str
        total = self.total

        tagged: None | str
        tagged = self.tagged

        partly_tagged: None | str
        partly_tagged = self.partly_tagged

        untagged: None | str
        untagged = self.untagged

        cannot_tag: None | str
        cannot_tag = self.cannot_tag

        unchecked: None | str
        unchecked = self.unchecked

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total": total,
                "tagged": tagged,
                "partly_tagged": partly_tagged,
                "untagged": untagged,
                "cannot_tag": cannot_tag,
                "unchecked": unchecked,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_total(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        total = _parse_total(d.pop("total"))

        def _parse_tagged(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tagged = _parse_tagged(d.pop("tagged"))

        def _parse_partly_tagged(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        partly_tagged = _parse_partly_tagged(d.pop("partly_tagged"))

        def _parse_untagged(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        untagged = _parse_untagged(d.pop("untagged"))

        def _parse_cannot_tag(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cannot_tag = _parse_cannot_tag(d.pop("cannot_tag"))

        def _parse_unchecked(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unchecked = _parse_unchecked(d.pop("unchecked"))

        get_account_inventory_response_200_summary_tag_coverage_spend_minor = cls(
            total=total,
            tagged=tagged,
            partly_tagged=partly_tagged,
            untagged=untagged,
            cannot_tag=cannot_tag,
            unchecked=unchecked,
        )

        get_account_inventory_response_200_summary_tag_coverage_spend_minor.additional_properties = d
        return get_account_inventory_response_200_summary_tag_coverage_spend_minor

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
