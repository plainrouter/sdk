from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ActionCopyResultExpectedCounts")


@_attrs_define
class ActionCopyResultExpectedCounts:
    """
    Attributes:
        campaign (int):
        ad_set (int):
        ad (int):
    """

    campaign: int
    ad_set: int
    ad: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        campaign = self.campaign

        ad_set = self.ad_set

        ad = self.ad

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "campaign": campaign,
                "ad_set": ad_set,
                "ad": ad,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        campaign = d.pop("campaign")

        ad_set = d.pop("ad_set")

        ad = d.pop("ad")

        action_copy_result_expected_counts = cls(
            campaign=campaign,
            ad_set=ad_set,
            ad=ad,
        )

        action_copy_result_expected_counts.additional_properties = d
        return action_copy_result_expected_counts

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
