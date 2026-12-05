from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_monthly_statements_response_200_statements_item_counted_journeys import (
        GetMonthlyStatementsResponse200StatementsItemCountedJourneys,
    )


T = TypeVar("T", bound="GetMonthlyStatementsResponse200StatementsItemCounted")


@_attrs_define
class GetMonthlyStatementsResponse200StatementsItemCounted:
    """
    Attributes:
        arrivals (int):
        conversions (int):
        journeys (GetMonthlyStatementsResponse200StatementsItemCountedJourneys):
    """

    arrivals: int
    conversions: int
    journeys: GetMonthlyStatementsResponse200StatementsItemCountedJourneys
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        arrivals = self.arrivals

        conversions = self.conversions

        journeys = self.journeys.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "arrivals": arrivals,
                "conversions": conversions,
                "journeys": journeys,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_monthly_statements_response_200_statements_item_counted_journeys import (
            GetMonthlyStatementsResponse200StatementsItemCountedJourneys,
        )

        d = dict(src_dict)
        arrivals = d.pop("arrivals")

        conversions = d.pop("conversions")

        journeys = GetMonthlyStatementsResponse200StatementsItemCountedJourneys.from_dict(d.pop("journeys"))

        get_monthly_statements_response_200_statements_item_counted = cls(
            arrivals=arrivals,
            conversions=conversions,
            journeys=journeys,
        )

        get_monthly_statements_response_200_statements_item_counted.additional_properties = d
        return get_monthly_statements_response_200_statements_item_counted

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
