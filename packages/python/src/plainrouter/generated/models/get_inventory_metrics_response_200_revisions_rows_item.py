from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_inventory_metrics_response_200_revisions_rows_item_new import (
        GetInventoryMetricsResponse200RevisionsRowsItemNew,
    )
    from ..models.get_inventory_metrics_response_200_revisions_rows_item_old import (
        GetInventoryMetricsResponse200RevisionsRowsItemOld,
    )


T = TypeVar("T", bound="GetInventoryMetricsResponse200RevisionsRowsItem")


@_attrs_define
class GetInventoryMetricsResponse200RevisionsRowsItem:
    """
    Attributes:
        date (str):
        revised_at (str):
        previous_read_at (str):
        account_currency (None | str):
        old (GetInventoryMetricsResponse200RevisionsRowsItemOld):
        new (GetInventoryMetricsResponse200RevisionsRowsItemNew):
    """

    date: str
    revised_at: str
    previous_read_at: str
    account_currency: None | str
    old: GetInventoryMetricsResponse200RevisionsRowsItemOld
    new: GetInventoryMetricsResponse200RevisionsRowsItemNew
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        date = self.date

        revised_at = self.revised_at

        previous_read_at = self.previous_read_at

        account_currency: None | str
        account_currency = self.account_currency

        old = self.old.to_dict()

        new = self.new.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "date": date,
                "revised_at": revised_at,
                "previous_read_at": previous_read_at,
                "account_currency": account_currency,
                "old": old,
                "new": new,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_inventory_metrics_response_200_revisions_rows_item_new import (
            GetInventoryMetricsResponse200RevisionsRowsItemNew,
        )
        from ..models.get_inventory_metrics_response_200_revisions_rows_item_old import (
            GetInventoryMetricsResponse200RevisionsRowsItemOld,
        )

        d = dict(src_dict)
        date = d.pop("date")

        revised_at = d.pop("revised_at")

        previous_read_at = d.pop("previous_read_at")

        def _parse_account_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        account_currency = _parse_account_currency(d.pop("account_currency"))

        old = GetInventoryMetricsResponse200RevisionsRowsItemOld.from_dict(d.pop("old"))

        new = GetInventoryMetricsResponse200RevisionsRowsItemNew.from_dict(d.pop("new"))

        get_inventory_metrics_response_200_revisions_rows_item = cls(
            date=date,
            revised_at=revised_at,
            previous_read_at=previous_read_at,
            account_currency=account_currency,
            old=old,
            new=new,
        )

        get_inventory_metrics_response_200_revisions_rows_item.additional_properties = d
        return get_inventory_metrics_response_200_revisions_rows_item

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
