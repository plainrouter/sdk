from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetInventoryMetricsResponse200RevisionsRowsItemOld")


@_attrs_define
class GetInventoryMetricsResponse200RevisionsRowsItemOld:
    """
    Attributes:
        spend (str):
        impressions (int):
        clicks (int):
        inline_link_clicks (int):
        purchases (str):
        purchase_value (str):
    """

    spend: str
    impressions: int
    clicks: int
    inline_link_clicks: int
    purchases: str
    purchase_value: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        spend = self.spend

        impressions = self.impressions

        clicks = self.clicks

        inline_link_clicks = self.inline_link_clicks

        purchases = self.purchases

        purchase_value = self.purchase_value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "spend": spend,
                "impressions": impressions,
                "clicks": clicks,
                "inline_link_clicks": inline_link_clicks,
                "purchases": purchases,
                "purchase_value": purchase_value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        spend = d.pop("spend")

        impressions = d.pop("impressions")

        clicks = d.pop("clicks")

        inline_link_clicks = d.pop("inline_link_clicks")

        purchases = d.pop("purchases")

        purchase_value = d.pop("purchase_value")

        get_inventory_metrics_response_200_revisions_rows_item_old = cls(
            spend=spend,
            impressions=impressions,
            clicks=clicks,
            inline_link_clicks=inline_link_clicks,
            purchases=purchases,
            purchase_value=purchase_value,
        )

        get_inventory_metrics_response_200_revisions_rows_item_old.additional_properties = d
        return get_inventory_metrics_response_200_revisions_rows_item_old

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
