from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_monthly_statements_response_200_statements_item_meta_type_0_changes_by_source_item import (
        GetMonthlyStatementsResponse200StatementsItemMetaType0ChangesBySourceItem,
    )
    from ..models.get_monthly_statements_response_200_statements_item_meta_type_0_purchase_value_item import (
        GetMonthlyStatementsResponse200StatementsItemMetaType0PurchaseValueItem,
    )
    from ..models.get_monthly_statements_response_200_statements_item_meta_type_0_revisions import (
        GetMonthlyStatementsResponse200StatementsItemMetaType0Revisions,
    )
    from ..models.get_monthly_statements_response_200_statements_item_meta_type_0_spend_item import (
        GetMonthlyStatementsResponse200StatementsItemMetaType0SpendItem,
    )


T = TypeVar("T", bound="GetMonthlyStatementsResponse200StatementsItemMetaType0")


@_attrs_define
class GetMonthlyStatementsResponse200StatementsItemMetaType0:
    """
    Attributes:
        spend (list[GetMonthlyStatementsResponse200StatementsItemMetaType0SpendItem]):
        impressions (int):
        clicks (int):
        inline_link_clicks (int):
        purchases (str):
        purchase_value (list[GetMonthlyStatementsResponse200StatementsItemMetaType0PurchaseValueItem]):
        days_with_figures (int):
        revisions (GetMonthlyStatementsResponse200StatementsItemMetaType0Revisions):
        changes_by_source (list[GetMonthlyStatementsResponse200StatementsItemMetaType0ChangesBySourceItem]):
    """

    spend: list[GetMonthlyStatementsResponse200StatementsItemMetaType0SpendItem]
    impressions: int
    clicks: int
    inline_link_clicks: int
    purchases: str
    purchase_value: list[GetMonthlyStatementsResponse200StatementsItemMetaType0PurchaseValueItem]
    days_with_figures: int
    revisions: GetMonthlyStatementsResponse200StatementsItemMetaType0Revisions
    changes_by_source: list[GetMonthlyStatementsResponse200StatementsItemMetaType0ChangesBySourceItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        spend = []
        for spend_item_data in self.spend:
            spend_item = spend_item_data.to_dict()
            spend.append(spend_item)

        impressions = self.impressions

        clicks = self.clicks

        inline_link_clicks = self.inline_link_clicks

        purchases = self.purchases

        purchase_value = []
        for purchase_value_item_data in self.purchase_value:
            purchase_value_item = purchase_value_item_data.to_dict()
            purchase_value.append(purchase_value_item)

        days_with_figures = self.days_with_figures

        revisions = self.revisions.to_dict()

        changes_by_source = []
        for changes_by_source_item_data in self.changes_by_source:
            changes_by_source_item = changes_by_source_item_data.to_dict()
            changes_by_source.append(changes_by_source_item)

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
                "days_with_figures": days_with_figures,
                "revisions": revisions,
                "changes_by_source": changes_by_source,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_monthly_statements_response_200_statements_item_meta_type_0_changes_by_source_item import (
            GetMonthlyStatementsResponse200StatementsItemMetaType0ChangesBySourceItem,
        )
        from ..models.get_monthly_statements_response_200_statements_item_meta_type_0_purchase_value_item import (
            GetMonthlyStatementsResponse200StatementsItemMetaType0PurchaseValueItem,
        )
        from ..models.get_monthly_statements_response_200_statements_item_meta_type_0_revisions import (
            GetMonthlyStatementsResponse200StatementsItemMetaType0Revisions,
        )
        from ..models.get_monthly_statements_response_200_statements_item_meta_type_0_spend_item import (
            GetMonthlyStatementsResponse200StatementsItemMetaType0SpendItem,
        )

        d = dict(src_dict)
        spend = []
        _spend = d.pop("spend")
        for spend_item_data in _spend:
            spend_item = GetMonthlyStatementsResponse200StatementsItemMetaType0SpendItem.from_dict(spend_item_data)

            spend.append(spend_item)

        impressions = d.pop("impressions")

        clicks = d.pop("clicks")

        inline_link_clicks = d.pop("inline_link_clicks")

        purchases = d.pop("purchases")

        purchase_value = []
        _purchase_value = d.pop("purchase_value")
        for purchase_value_item_data in _purchase_value:
            purchase_value_item = GetMonthlyStatementsResponse200StatementsItemMetaType0PurchaseValueItem.from_dict(
                purchase_value_item_data
            )

            purchase_value.append(purchase_value_item)

        days_with_figures = d.pop("days_with_figures")

        revisions = GetMonthlyStatementsResponse200StatementsItemMetaType0Revisions.from_dict(d.pop("revisions"))

        changes_by_source = []
        _changes_by_source = d.pop("changes_by_source")
        for changes_by_source_item_data in _changes_by_source:
            changes_by_source_item = (
                GetMonthlyStatementsResponse200StatementsItemMetaType0ChangesBySourceItem.from_dict(
                    changes_by_source_item_data
                )
            )

            changes_by_source.append(changes_by_source_item)

        get_monthly_statements_response_200_statements_item_meta_type_0 = cls(
            spend=spend,
            impressions=impressions,
            clicks=clicks,
            inline_link_clicks=inline_link_clicks,
            purchases=purchases,
            purchase_value=purchase_value,
            days_with_figures=days_with_figures,
            revisions=revisions,
            changes_by_source=changes_by_source,
        )

        get_monthly_statements_response_200_statements_item_meta_type_0.additional_properties = d
        return get_monthly_statements_response_200_statements_item_meta_type_0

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
