from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_arrivals_comparison_response_200_purchases_type_0_daily_item import (
        GetArrivalsComparisonResponse200PurchasesType0DailyItem,
    )


T = TypeVar("T", bound="GetArrivalsComparisonResponse200PurchasesType0")


@_attrs_define
class GetArrivalsComparisonResponse200PurchasesType0:
    """
    Attributes:
        label (str):
        basis_note (str):
        claim_notice (str):
        attribution_label (None | str):
        attribution_settings (list[str]):
        window_start_date (None | str):
        window_end_date (None | str):
        meta_reported_purchases (int | None):
        plainrouter_accepted_purchases (int | None):
        daily (list[GetArrivalsComparisonResponse200PurchasesType0DailyItem]):
    """

    label: str
    basis_note: str
    claim_notice: str
    attribution_label: None | str
    attribution_settings: list[str]
    window_start_date: None | str
    window_end_date: None | str
    meta_reported_purchases: int | None
    plainrouter_accepted_purchases: int | None
    daily: list[GetArrivalsComparisonResponse200PurchasesType0DailyItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        basis_note = self.basis_note

        claim_notice = self.claim_notice

        attribution_label: None | str
        attribution_label = self.attribution_label

        attribution_settings = self.attribution_settings

        window_start_date: None | str
        window_start_date = self.window_start_date

        window_end_date: None | str
        window_end_date = self.window_end_date

        meta_reported_purchases: int | None
        meta_reported_purchases = self.meta_reported_purchases

        plainrouter_accepted_purchases: int | None
        plainrouter_accepted_purchases = self.plainrouter_accepted_purchases

        daily = []
        for daily_item_data in self.daily:
            daily_item = daily_item_data.to_dict()
            daily.append(daily_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "label": label,
                "basis_note": basis_note,
                "claim_notice": claim_notice,
                "attribution_label": attribution_label,
                "attribution_settings": attribution_settings,
                "window_start_date": window_start_date,
                "window_end_date": window_end_date,
                "meta_reported_purchases": meta_reported_purchases,
                "plainrouter_accepted_purchases": plainrouter_accepted_purchases,
                "daily": daily,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_arrivals_comparison_response_200_purchases_type_0_daily_item import (
            GetArrivalsComparisonResponse200PurchasesType0DailyItem,
        )

        d = dict(src_dict)
        label = d.pop("label")

        basis_note = d.pop("basis_note")

        claim_notice = d.pop("claim_notice")

        def _parse_attribution_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        attribution_label = _parse_attribution_label(d.pop("attribution_label"))

        attribution_settings = cast(list[str], d.pop("attribution_settings"))

        def _parse_window_start_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        window_start_date = _parse_window_start_date(d.pop("window_start_date"))

        def _parse_window_end_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        window_end_date = _parse_window_end_date(d.pop("window_end_date"))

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

        daily = []
        _daily = d.pop("daily")
        for daily_item_data in _daily:
            daily_item = GetArrivalsComparisonResponse200PurchasesType0DailyItem.from_dict(daily_item_data)

            daily.append(daily_item)

        get_arrivals_comparison_response_200_purchases_type_0 = cls(
            label=label,
            basis_note=basis_note,
            claim_notice=claim_notice,
            attribution_label=attribution_label,
            attribution_settings=attribution_settings,
            window_start_date=window_start_date,
            window_end_date=window_end_date,
            meta_reported_purchases=meta_reported_purchases,
            plainrouter_accepted_purchases=plainrouter_accepted_purchases,
            daily=daily,
        )

        get_arrivals_comparison_response_200_purchases_type_0.additional_properties = d
        return get_arrivals_comparison_response_200_purchases_type_0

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
