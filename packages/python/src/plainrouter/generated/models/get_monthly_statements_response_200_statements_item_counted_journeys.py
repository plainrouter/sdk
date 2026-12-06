from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item import (
        GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItem,
    )


T = TypeVar("T", bound="GetMonthlyStatementsResponse200StatementsItemCountedJourneys")


@_attrs_define
class GetMonthlyStatementsResponse200StatementsItemCountedJourneys:
    """
    Attributes:
        model (str):
        lookback_days (int):
        kinds (list[GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItem]):
    """

    model: str
    lookback_days: int
    kinds: list[GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        model = self.model

        lookback_days = self.lookback_days

        kinds = []
        for kinds_item_data in self.kinds:
            kinds_item = kinds_item_data.to_dict()
            kinds.append(kinds_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "model": model,
                "lookback_days": lookback_days,
                "kinds": kinds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item import (
            GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItem,
        )

        d = dict(src_dict)
        model = d.pop("model")

        lookback_days = d.pop("lookback_days")

        kinds = []
        _kinds = d.pop("kinds")
        for kinds_item_data in _kinds:
            kinds_item = GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItem.from_dict(
                kinds_item_data
            )

            kinds.append(kinds_item)

        get_monthly_statements_response_200_statements_item_counted_journeys = cls(
            model=model,
            lookback_days=lookback_days,
            kinds=kinds,
        )

        get_monthly_statements_response_200_statements_item_counted_journeys.additional_properties = d
        return get_monthly_statements_response_200_statements_item_counted_journeys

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
