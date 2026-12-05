from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetArrivalsComparisonResponse200PlatformDailyItem")


@_attrs_define
class GetArrivalsComparisonResponse200PlatformDailyItem:
    """
    Attributes:
        date (str):
        status (str):
        status_label (str):
        platform_claimed_clicks (int | None):
        platform_impressions (int | None):
        platform_spend (None | str):
        currency (None | str):
    """

    date: str
    status: str
    status_label: str
    platform_claimed_clicks: int | None
    platform_impressions: int | None
    platform_spend: None | str
    currency: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date = self.date

        status = self.status

        status_label = self.status_label

        platform_claimed_clicks: int | None
        platform_claimed_clicks = self.platform_claimed_clicks

        platform_impressions: int | None
        platform_impressions = self.platform_impressions

        platform_spend: None | str
        platform_spend = self.platform_spend

        currency: None | str
        currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "date": date,
                "status": status,
                "status_label": status_label,
                "platform_claimed_clicks": platform_claimed_clicks,
                "platform_impressions": platform_impressions,
                "platform_spend": platform_spend,
                "currency": currency,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        date = d.pop("date")

        status = d.pop("status")

        status_label = d.pop("status_label")

        def _parse_platform_claimed_clicks(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        platform_claimed_clicks = _parse_platform_claimed_clicks(d.pop("platform_claimed_clicks"))

        def _parse_platform_impressions(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        platform_impressions = _parse_platform_impressions(d.pop("platform_impressions"))

        def _parse_platform_spend(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        platform_spend = _parse_platform_spend(d.pop("platform_spend"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        get_arrivals_comparison_response_200_platform_daily_item = cls(
            date=date,
            status=status,
            status_label=status_label,
            platform_claimed_clicks=platform_claimed_clicks,
            platform_impressions=platform_impressions,
            platform_spend=platform_spend,
            currency=currency,
        )

        get_arrivals_comparison_response_200_platform_daily_item.additional_properties = d
        return get_arrivals_comparison_response_200_platform_daily_item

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
