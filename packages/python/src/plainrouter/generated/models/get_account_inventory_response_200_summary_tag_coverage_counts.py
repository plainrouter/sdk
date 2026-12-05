from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetAccountInventoryResponse200SummaryTagCoverageCounts")


@_attrs_define
class GetAccountInventoryResponse200SummaryTagCoverageCounts:
    """
    Attributes:
        tagged (int):
        partly_tagged (int):
        untagged (int):
        cannot_tag (int):
        unchecked (int):
    """

    tagged: int
    partly_tagged: int
    untagged: int
    cannot_tag: int
    unchecked: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tagged = self.tagged

        partly_tagged = self.partly_tagged

        untagged = self.untagged

        cannot_tag = self.cannot_tag

        unchecked = self.unchecked

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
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
        tagged = d.pop("tagged")

        partly_tagged = d.pop("partly_tagged")

        untagged = d.pop("untagged")

        cannot_tag = d.pop("cannot_tag")

        unchecked = d.pop("unchecked")

        get_account_inventory_response_200_summary_tag_coverage_counts = cls(
            tagged=tagged,
            partly_tagged=partly_tagged,
            untagged=untagged,
            cannot_tag=cannot_tag,
            unchecked=unchecked,
        )

        get_account_inventory_response_200_summary_tag_coverage_counts.additional_properties = d
        return get_account_inventory_response_200_summary_tag_coverage_counts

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
