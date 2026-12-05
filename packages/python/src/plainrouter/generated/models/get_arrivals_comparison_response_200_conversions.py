from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_arrivals_comparison_response_200_conversions_period import (
        GetArrivalsComparisonResponse200ConversionsPeriod,
    )


T = TypeVar("T", bound="GetArrivalsComparisonResponse200Conversions")


@_attrs_define
class GetArrivalsComparisonResponse200Conversions:
    """
    Attributes:
        count (int | None):
        effective_choices (list[str]):
        selection_version (str):
        period (GetArrivalsComparisonResponse200ConversionsPeriod):
        availability (str):
    """

    count: int | None
    effective_choices: list[str]
    selection_version: str
    period: GetArrivalsComparisonResponse200ConversionsPeriod
    availability: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        count: int | None
        count = self.count

        effective_choices = self.effective_choices

        selection_version = self.selection_version

        period = self.period.to_dict()

        availability = self.availability

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "count": count,
                "effective_choices": effective_choices,
                "selection_version": selection_version,
                "period": period,
                "availability": availability,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_arrivals_comparison_response_200_conversions_period import (
            GetArrivalsComparisonResponse200ConversionsPeriod,
        )

        d = dict(src_dict)

        def _parse_count(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        count = _parse_count(d.pop("count"))

        effective_choices = cast(list[str], d.pop("effective_choices"))

        selection_version = d.pop("selection_version")

        period = GetArrivalsComparisonResponse200ConversionsPeriod.from_dict(d.pop("period"))

        availability = d.pop("availability")

        get_arrivals_comparison_response_200_conversions = cls(
            count=count,
            effective_choices=effective_choices,
            selection_version=selection_version,
            period=period,
            availability=availability,
        )

        get_arrivals_comparison_response_200_conversions.additional_properties = d
        return get_arrivals_comparison_response_200_conversions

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
