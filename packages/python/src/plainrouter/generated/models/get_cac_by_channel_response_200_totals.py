from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_cac_by_channel_response_200_totals_spend_by_currency import (
        GetCacByChannelResponse200TotalsSpendByCurrency,
    )


T = TypeVar("T", bound="GetCacByChannelResponse200Totals")


@_attrs_define
class GetCacByChannelResponse200Totals:
    """
    Attributes:
        earned (str):
        spend_by_currency (GetCacByChannelResponse200TotalsSpendByCurrency):
    """

    earned: str
    spend_by_currency: GetCacByChannelResponse200TotalsSpendByCurrency
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        earned = self.earned

        spend_by_currency = self.spend_by_currency.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "earned": earned,
                "spend_by_currency": spend_by_currency,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_cac_by_channel_response_200_totals_spend_by_currency import (
            GetCacByChannelResponse200TotalsSpendByCurrency,
        )

        d = dict(src_dict)
        earned = d.pop("earned")

        spend_by_currency = GetCacByChannelResponse200TotalsSpendByCurrency.from_dict(d.pop("spend_by_currency"))

        get_cac_by_channel_response_200_totals = cls(
            earned=earned,
            spend_by_currency=spend_by_currency,
        )

        get_cac_by_channel_response_200_totals.additional_properties = d
        return get_cac_by_channel_response_200_totals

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
