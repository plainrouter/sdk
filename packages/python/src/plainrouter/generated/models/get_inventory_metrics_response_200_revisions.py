from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_inventory_metrics_response_200_revisions_rows_item import (
        GetInventoryMetricsResponse200RevisionsRowsItem,
    )


T = TypeVar("T", bound="GetInventoryMetricsResponse200Revisions")


@_attrs_define
class GetInventoryMetricsResponse200Revisions:
    """Only with include_revisions; the same block as MCP. What Meta changed on days already read in full, newest first:
    one row each time a later read changed the account totals of a day whose earlier read was made after next local
    midnight plus ten minutes. Dates are account-local YYYY-MM-DD, times ISO 8601 UTC, spend and purchase_value decimal
    strings in major units of account_currency. A day still filling up, a first read and an unchanged read are never
    listed. Changes made before Plainrouter began recording them are not listed. revised_at and previous_read_at are
    when each read started; when an older read finishes after a newer one, revised_at is earlier than previous_read_at,
    and that row and the next one for the day reflect the late read, not a change by Meta. At most 100 rows and never
    more than the page has room for, with the full count; object filters and the cursor do not apply.

        Attributes:
            rows (list[GetInventoryMetricsResponse200RevisionsRowsItem]):
            count (int):
            capped (bool):
    """

    rows: list[GetInventoryMetricsResponse200RevisionsRowsItem]
    count: int
    capped: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        count = self.count

        capped = self.capped

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rows": rows,
                "count": count,
                "capped": capped,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_inventory_metrics_response_200_revisions_rows_item import (
            GetInventoryMetricsResponse200RevisionsRowsItem,
        )

        d = dict(src_dict)
        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = GetInventoryMetricsResponse200RevisionsRowsItem.from_dict(rows_item_data)

            rows.append(rows_item)

        count = d.pop("count")

        capped = d.pop("capped")

        get_inventory_metrics_response_200_revisions = cls(
            rows=rows,
            count=count,
            capped=capped,
        )

        get_inventory_metrics_response_200_revisions.additional_properties = d
        return get_inventory_metrics_response_200_revisions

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
