from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_account_inventory_response_200_summary_by_level import (
        GetAccountInventoryResponse200SummaryByLevel,
    )
    from ..models.get_account_inventory_response_200_summary_tag_coverage import (
        GetAccountInventoryResponse200SummaryTagCoverage,
    )


T = TypeVar("T", bound="GetAccountInventoryResponse200Summary")


@_attrs_define
class GetAccountInventoryResponse200Summary:
    """
    Attributes:
        total (int):
        by_level (GetAccountInventoryResponse200SummaryByLevel):
        tag_coverage (GetAccountInventoryResponse200SummaryTagCoverage):
    """

    total: int
    by_level: GetAccountInventoryResponse200SummaryByLevel
    tag_coverage: GetAccountInventoryResponse200SummaryTagCoverage
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total = self.total

        by_level = self.by_level.to_dict()

        tag_coverage = self.tag_coverage.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total": total,
                "by_level": by_level,
                "tag_coverage": tag_coverage,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_account_inventory_response_200_summary_by_level import (
            GetAccountInventoryResponse200SummaryByLevel,
        )
        from ..models.get_account_inventory_response_200_summary_tag_coverage import (
            GetAccountInventoryResponse200SummaryTagCoverage,
        )

        d = dict(src_dict)
        total = d.pop("total")

        by_level = GetAccountInventoryResponse200SummaryByLevel.from_dict(d.pop("by_level"))

        tag_coverage = GetAccountInventoryResponse200SummaryTagCoverage.from_dict(d.pop("tag_coverage"))

        get_account_inventory_response_200_summary = cls(
            total=total,
            by_level=by_level,
            tag_coverage=tag_coverage,
        )

        get_account_inventory_response_200_summary.additional_properties = d
        return get_account_inventory_response_200_summary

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
