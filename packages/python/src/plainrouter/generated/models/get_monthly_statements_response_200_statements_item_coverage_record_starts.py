from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_monthly_statements_response_200_statements_item_coverage_record_starts_counted import (
        GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsCounted,
    )
    from ..models.get_monthly_statements_response_200_statements_item_coverage_record_starts_meta_changes import (
        GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsMetaChanges,
    )
    from ..models.get_monthly_statements_response_200_statements_item_coverage_record_starts_meta_spend import (
        GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsMetaSpend,
    )
    from ..models.get_monthly_statements_response_200_statements_item_coverage_record_starts_revenue_type_0 import (
        GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsRevenueType0,
    )


T = TypeVar("T", bound="GetMonthlyStatementsResponse200StatementsItemCoverageRecordStarts")


@_attrs_define
class GetMonthlyStatementsResponse200StatementsItemCoverageRecordStarts:
    """
    Attributes:
        counted (GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsCounted):
        meta_spend (GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsMetaSpend):
        meta_changes (GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsMetaChanges):
        revenue (GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsRevenueType0 | None):
    """

    counted: GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsCounted
    meta_spend: GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsMetaSpend
    meta_changes: GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsMetaChanges
    revenue: GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsRevenueType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_monthly_statements_response_200_statements_item_coverage_record_starts_revenue_type_0 import (
            GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsRevenueType0,
        )

        counted = self.counted.to_dict()

        meta_spend = self.meta_spend.to_dict()

        meta_changes = self.meta_changes.to_dict()

        revenue: dict[str, Any] | None
        if isinstance(self.revenue, GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsRevenueType0):
            revenue = self.revenue.to_dict()
        else:
            revenue = self.revenue

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "counted": counted,
                "meta_spend": meta_spend,
                "meta_changes": meta_changes,
                "revenue": revenue,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_monthly_statements_response_200_statements_item_coverage_record_starts_counted import (
            GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsCounted,
        )
        from ..models.get_monthly_statements_response_200_statements_item_coverage_record_starts_meta_changes import (
            GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsMetaChanges,
        )
        from ..models.get_monthly_statements_response_200_statements_item_coverage_record_starts_meta_spend import (
            GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsMetaSpend,
        )
        from ..models.get_monthly_statements_response_200_statements_item_coverage_record_starts_revenue_type_0 import (
            GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsRevenueType0,
        )

        d = dict(src_dict)
        counted = GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsCounted.from_dict(d.pop("counted"))

        meta_spend = GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsMetaSpend.from_dict(
            d.pop("meta_spend")
        )

        meta_changes = GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsMetaChanges.from_dict(
            d.pop("meta_changes")
        )

        def _parse_revenue(
            data: object,
        ) -> GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsRevenueType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                revenue_type_0 = (
                    GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsRevenueType0.from_dict(data)
                )

                return revenue_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetMonthlyStatementsResponse200StatementsItemCoverageRecordStartsRevenueType0 | None, data)

        revenue = _parse_revenue(d.pop("revenue"))

        get_monthly_statements_response_200_statements_item_coverage_record_starts = cls(
            counted=counted,
            meta_spend=meta_spend,
            meta_changes=meta_changes,
            revenue=revenue,
        )

        get_monthly_statements_response_200_statements_item_coverage_record_starts.additional_properties = d
        return get_monthly_statements_response_200_statements_item_coverage_record_starts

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
