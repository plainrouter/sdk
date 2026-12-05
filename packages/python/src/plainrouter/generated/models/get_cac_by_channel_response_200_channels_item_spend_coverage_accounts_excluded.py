from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetCacByChannelResponse200ChannelsItemSpendCoverageAccountsExcluded")


@_attrs_define
class GetCacByChannelResponse200ChannelsItemSpendCoverageAccountsExcluded:
    """
    Attributes:
        scope (int):
        inactive (int):
        disconnected (int):
    """

    scope: int
    inactive: int
    disconnected: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scope = self.scope

        inactive = self.inactive

        disconnected = self.disconnected

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scope": scope,
                "inactive": inactive,
                "disconnected": disconnected,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        scope = d.pop("scope")

        inactive = d.pop("inactive")

        disconnected = d.pop("disconnected")

        get_cac_by_channel_response_200_channels_item_spend_coverage_accounts_excluded = cls(
            scope=scope,
            inactive=inactive,
            disconnected=disconnected,
        )

        get_cac_by_channel_response_200_channels_item_spend_coverage_accounts_excluded.additional_properties = d
        return get_cac_by_channel_response_200_channels_item_spend_coverage_accounts_excluded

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
