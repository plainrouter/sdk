from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetArrivalsComparisonResponse200PlatformSpendType0")


@_attrs_define
class GetArrivalsComparisonResponse200PlatformSpendType0:
    """
    Attributes:
        amount (str):
        currency (str):
        zero (bool):
        status_message (None | str):
    """

    amount: str
    currency: str
    zero: bool
    status_message: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        currency = self.currency

        zero = self.zero

        status_message: None | str
        status_message = self.status_message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "currency": currency,
                "zero": zero,
                "status_message": status_message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        currency = d.pop("currency")

        zero = d.pop("zero")

        def _parse_status_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status_message = _parse_status_message(d.pop("status_message"))

        get_arrivals_comparison_response_200_platform_spend_type_0 = cls(
            amount=amount,
            currency=currency,
            zero=zero,
            status_message=status_message,
        )

        get_arrivals_comparison_response_200_platform_spend_type_0.additional_properties = d
        return get_arrivals_comparison_response_200_platform_spend_type_0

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
