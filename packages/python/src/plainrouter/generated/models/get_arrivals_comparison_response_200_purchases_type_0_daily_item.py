from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetArrivalsComparisonResponse200PurchasesType0DailyItem")


@_attrs_define
class GetArrivalsComparisonResponse200PurchasesType0DailyItem:
    """
    Attributes:
        date (str):
        meta_reported_purchases (int | None):
        plainrouter_accepted_purchases (int | None):
        attribution_setting (None | str):
        read_at (None | str):
    """

    date: str
    meta_reported_purchases: int | None
    plainrouter_accepted_purchases: int | None
    attribution_setting: None | str
    read_at: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date = self.date

        meta_reported_purchases: int | None
        meta_reported_purchases = self.meta_reported_purchases

        plainrouter_accepted_purchases: int | None
        plainrouter_accepted_purchases = self.plainrouter_accepted_purchases

        attribution_setting: None | str
        attribution_setting = self.attribution_setting

        read_at: None | str
        read_at = self.read_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "date": date,
                "meta_reported_purchases": meta_reported_purchases,
                "plainrouter_accepted_purchases": plainrouter_accepted_purchases,
                "attribution_setting": attribution_setting,
                "read_at": read_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        date = d.pop("date")

        def _parse_meta_reported_purchases(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        meta_reported_purchases = _parse_meta_reported_purchases(d.pop("meta_reported_purchases"))

        def _parse_plainrouter_accepted_purchases(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        plainrouter_accepted_purchases = _parse_plainrouter_accepted_purchases(d.pop("plainrouter_accepted_purchases"))

        def _parse_attribution_setting(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        attribution_setting = _parse_attribution_setting(d.pop("attribution_setting"))

        def _parse_read_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        read_at = _parse_read_at(d.pop("read_at"))

        get_arrivals_comparison_response_200_purchases_type_0_daily_item = cls(
            date=date,
            meta_reported_purchases=meta_reported_purchases,
            plainrouter_accepted_purchases=plainrouter_accepted_purchases,
            attribution_setting=attribution_setting,
            read_at=read_at,
        )

        get_arrivals_comparison_response_200_purchases_type_0_daily_item.additional_properties = d
        return get_arrivals_comparison_response_200_purchases_type_0_daily_item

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
