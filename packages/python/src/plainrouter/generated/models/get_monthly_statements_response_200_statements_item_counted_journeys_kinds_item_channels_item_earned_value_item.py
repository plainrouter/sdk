from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar(
    "T", bound="GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItemChannelsItemEarnedValueItem"
)


@_attrs_define
class GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItemChannelsItemEarnedValueItem:
    """
    Attributes:
        currency (None | str):
        amount (str):
    """

    currency: None | str
    amount: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency: None | str
        currency = self.currency

        amount = self.amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "currency": currency,
                "amount": amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        amount = d.pop("amount")

        get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item_channels_item_earned_value_item = cls(
            currency=currency,
            amount=amount,
        )

        get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item_channels_item_earned_value_item.additional_properties = d
        return get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item_channels_item_earned_value_item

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
