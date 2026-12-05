from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_arrivals_comparison_response_200_coverage_record_starts_counted import (
        GetArrivalsComparisonResponse200CoverageRecordStartsCounted,
    )
    from ..models.get_arrivals_comparison_response_200_coverage_record_starts_meta_changes import (
        GetArrivalsComparisonResponse200CoverageRecordStartsMetaChanges,
    )
    from ..models.get_arrivals_comparison_response_200_coverage_record_starts_meta_spend import (
        GetArrivalsComparisonResponse200CoverageRecordStartsMetaSpend,
    )
    from ..models.get_arrivals_comparison_response_200_coverage_record_starts_revenue_type_0 import (
        GetArrivalsComparisonResponse200CoverageRecordStartsRevenueType0,
    )


T = TypeVar("T", bound="GetArrivalsComparisonResponse200CoverageRecordStarts")


@_attrs_define
class GetArrivalsComparisonResponse200CoverageRecordStarts:
    """
    Attributes:
        counted (GetArrivalsComparisonResponse200CoverageRecordStartsCounted):
        meta_spend (GetArrivalsComparisonResponse200CoverageRecordStartsMetaSpend):
        meta_changes (GetArrivalsComparisonResponse200CoverageRecordStartsMetaChanges):
        revenue (GetArrivalsComparisonResponse200CoverageRecordStartsRevenueType0 | None):
    """

    counted: GetArrivalsComparisonResponse200CoverageRecordStartsCounted
    meta_spend: GetArrivalsComparisonResponse200CoverageRecordStartsMetaSpend
    meta_changes: GetArrivalsComparisonResponse200CoverageRecordStartsMetaChanges
    revenue: GetArrivalsComparisonResponse200CoverageRecordStartsRevenueType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_arrivals_comparison_response_200_coverage_record_starts_revenue_type_0 import (
            GetArrivalsComparisonResponse200CoverageRecordStartsRevenueType0,
        )

        counted = self.counted.to_dict()

        meta_spend = self.meta_spend.to_dict()

        meta_changes = self.meta_changes.to_dict()

        revenue: dict[str, Any] | None
        if isinstance(self.revenue, GetArrivalsComparisonResponse200CoverageRecordStartsRevenueType0):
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
        from ..models.get_arrivals_comparison_response_200_coverage_record_starts_counted import (
            GetArrivalsComparisonResponse200CoverageRecordStartsCounted,
        )
        from ..models.get_arrivals_comparison_response_200_coverage_record_starts_meta_changes import (
            GetArrivalsComparisonResponse200CoverageRecordStartsMetaChanges,
        )
        from ..models.get_arrivals_comparison_response_200_coverage_record_starts_meta_spend import (
            GetArrivalsComparisonResponse200CoverageRecordStartsMetaSpend,
        )
        from ..models.get_arrivals_comparison_response_200_coverage_record_starts_revenue_type_0 import (
            GetArrivalsComparisonResponse200CoverageRecordStartsRevenueType0,
        )

        d = dict(src_dict)
        counted = GetArrivalsComparisonResponse200CoverageRecordStartsCounted.from_dict(d.pop("counted"))

        meta_spend = GetArrivalsComparisonResponse200CoverageRecordStartsMetaSpend.from_dict(d.pop("meta_spend"))

        meta_changes = GetArrivalsComparisonResponse200CoverageRecordStartsMetaChanges.from_dict(d.pop("meta_changes"))

        def _parse_revenue(data: object) -> GetArrivalsComparisonResponse200CoverageRecordStartsRevenueType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                revenue_type_0 = GetArrivalsComparisonResponse200CoverageRecordStartsRevenueType0.from_dict(data)

                return revenue_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetArrivalsComparisonResponse200CoverageRecordStartsRevenueType0 | None, data)

        revenue = _parse_revenue(d.pop("revenue"))

        get_arrivals_comparison_response_200_coverage_record_starts = cls(
            counted=counted,
            meta_spend=meta_spend,
            meta_changes=meta_changes,
            revenue=revenue,
        )

        get_arrivals_comparison_response_200_coverage_record_starts.additional_properties = d
        return get_arrivals_comparison_response_200_coverage_record_starts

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
