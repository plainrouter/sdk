from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_cac_by_channel_response_200_spend_accounts_item import GetCacByChannelResponse200SpendAccountsItem
    from ..models.get_cac_by_channel_response_200_spend_totals_item import GetCacByChannelResponse200SpendTotalsItem


T = TypeVar("T", bound="GetCacByChannelResponse200Spend")


@_attrs_define
class GetCacByChannelResponse200Spend:
    """
    Attributes:
        basis (str):
        alignment (str):
        sources (list[str]):
        accounts (list[GetCacByChannelResponse200SpendAccountsItem]):
        totals (list[GetCacByChannelResponse200SpendTotalsItem]):
    """

    basis: str
    alignment: str
    sources: list[str]
    accounts: list[GetCacByChannelResponse200SpendAccountsItem]
    totals: list[GetCacByChannelResponse200SpendTotalsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        basis = self.basis

        alignment = self.alignment

        sources = self.sources

        accounts = []
        for accounts_item_data in self.accounts:
            accounts_item = accounts_item_data.to_dict()
            accounts.append(accounts_item)

        totals = []
        for totals_item_data in self.totals:
            totals_item = totals_item_data.to_dict()
            totals.append(totals_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "basis": basis,
                "alignment": alignment,
                "sources": sources,
                "accounts": accounts,
                "totals": totals,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_cac_by_channel_response_200_spend_accounts_item import (
            GetCacByChannelResponse200SpendAccountsItem,
        )
        from ..models.get_cac_by_channel_response_200_spend_totals_item import GetCacByChannelResponse200SpendTotalsItem

        d = dict(src_dict)
        basis = d.pop("basis")

        alignment = d.pop("alignment")

        sources = cast(list[str], d.pop("sources"))

        accounts = []
        _accounts = d.pop("accounts")
        for accounts_item_data in _accounts:
            accounts_item = GetCacByChannelResponse200SpendAccountsItem.from_dict(accounts_item_data)

            accounts.append(accounts_item)

        totals = []
        _totals = d.pop("totals")
        for totals_item_data in _totals:
            totals_item = GetCacByChannelResponse200SpendTotalsItem.from_dict(totals_item_data)

            totals.append(totals_item)

        get_cac_by_channel_response_200_spend = cls(
            basis=basis,
            alignment=alignment,
            sources=sources,
            accounts=accounts,
            totals=totals,
        )

        get_cac_by_channel_response_200_spend.additional_properties = d
        return get_cac_by_channel_response_200_spend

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
