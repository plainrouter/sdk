from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetCacByChannelResponse200SpendTotalsItem")


@_attrs_define
class GetCacByChannelResponse200SpendTotalsItem:
    """
    Attributes:
        currency (str):
        amount (str):
        latest_spend_date (None | str):
        source_tables (list[str]):
    """

    currency: str
    amount: str
    latest_spend_date: None | str
    source_tables: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        amount = self.amount

        latest_spend_date: None | str
        latest_spend_date = self.latest_spend_date

        source_tables = self.source_tables

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "currency": currency,
                "amount": amount,
                "latest_spend_date": latest_spend_date,
                "source_tables": source_tables,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        currency = d.pop("currency")

        amount = d.pop("amount")

        def _parse_latest_spend_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        latest_spend_date = _parse_latest_spend_date(d.pop("latest_spend_date"))

        source_tables = cast(list[str], d.pop("source_tables"))

        get_cac_by_channel_response_200_spend_totals_item = cls(
            currency=currency,
            amount=amount,
            latest_spend_date=latest_spend_date,
            source_tables=source_tables,
        )

        get_cac_by_channel_response_200_spend_totals_item.additional_properties = d
        return get_cac_by_channel_response_200_spend_totals_item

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
