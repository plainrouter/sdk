from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_report_rows_monthly_statements_response_200_rows_item import (
        GetReportRowsMonthlyStatementsResponse200RowsItem,
    )


T = TypeVar("T", bound="GetReportRowsMonthlyStatementsResponse200")


@_attrs_define
class GetReportRowsMonthlyStatementsResponse200:
    """
    Attributes:
        table (Literal['monthly-statements']):
        generated_at (str): When these rows were read. A repeat read within the cache time can return the same rows
            until new data lands.
        has_more (bool):
        rows (list[GetReportRowsMonthlyStatementsResponse200RowsItem]):
    """

    table: Literal["monthly-statements"]
    generated_at: str
    has_more: bool
    rows: list[GetReportRowsMonthlyStatementsResponse200RowsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        table = self.table

        generated_at = self.generated_at

        has_more = self.has_more

        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "table": table,
                "generated_at": generated_at,
                "has_more": has_more,
                "rows": rows,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_report_rows_monthly_statements_response_200_rows_item import (
            GetReportRowsMonthlyStatementsResponse200RowsItem,
        )

        d = dict(src_dict)
        table = cast(Literal["monthly-statements"], d.pop("table"))
        if table != "monthly-statements":
            raise ValueError(f"table must match const 'monthly-statements', got '{table}'")

        generated_at = d.pop("generated_at")

        has_more = d.pop("has_more")

        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = GetReportRowsMonthlyStatementsResponse200RowsItem.from_dict(rows_item_data)

            rows.append(rows_item)

        get_report_rows_monthly_statements_response_200 = cls(
            table=table,
            generated_at=generated_at,
            has_more=has_more,
            rows=rows,
        )

        get_report_rows_monthly_statements_response_200.additional_properties = d
        return get_report_rows_monthly_statements_response_200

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
