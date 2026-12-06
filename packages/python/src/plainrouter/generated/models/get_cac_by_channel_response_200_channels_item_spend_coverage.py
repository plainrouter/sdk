from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_cac_by_channel_response_200_channels_item_spend_coverage_accounts_excluded import (
        GetCacByChannelResponse200ChannelsItemSpendCoverageAccountsExcluded,
    )


T = TypeVar("T", bound="GetCacByChannelResponse200ChannelsItemSpendCoverage")


@_attrs_define
class GetCacByChannelResponse200ChannelsItemSpendCoverage:
    """
    Attributes:
        complete (bool):
        accounts_excluded (GetCacByChannelResponse200ChannelsItemSpendCoverageAccountsExcluded):
        excluded_account_count (int):
    """

    complete: bool
    accounts_excluded: GetCacByChannelResponse200ChannelsItemSpendCoverageAccountsExcluded
    excluded_account_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        complete = self.complete

        accounts_excluded = self.accounts_excluded.to_dict()

        excluded_account_count = self.excluded_account_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "complete": complete,
                "accounts_excluded": accounts_excluded,
                "excluded_account_count": excluded_account_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_cac_by_channel_response_200_channels_item_spend_coverage_accounts_excluded import (
            GetCacByChannelResponse200ChannelsItemSpendCoverageAccountsExcluded,
        )

        d = dict(src_dict)
        complete = d.pop("complete")

        accounts_excluded = GetCacByChannelResponse200ChannelsItemSpendCoverageAccountsExcluded.from_dict(
            d.pop("accounts_excluded")
        )

        excluded_account_count = d.pop("excluded_account_count")

        get_cac_by_channel_response_200_channels_item_spend_coverage = cls(
            complete=complete,
            accounts_excluded=accounts_excluded,
            excluded_account_count=excluded_account_count,
        )

        get_cac_by_channel_response_200_channels_item_spend_coverage.additional_properties = d
        return get_cac_by_channel_response_200_channels_item_spend_coverage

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
