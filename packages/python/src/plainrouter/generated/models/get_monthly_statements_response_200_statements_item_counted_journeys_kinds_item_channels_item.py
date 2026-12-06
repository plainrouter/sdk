from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item_channels_item_earned_value_item import (
        GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItemChannelsItemEarnedValueItem,
    )


T = TypeVar("T", bound="GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItemChannelsItem")


@_attrs_define
class GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItemChannelsItem:
    """
    Attributes:
        channel (str):
        appeared_in (int):
        earned (str):
        earned_value
            (list[GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItemChannelsItemEarnedValueItem]):
    """

    channel: str
    appeared_in: int
    earned: str
    earned_value: list[GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItemChannelsItemEarnedValueItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel = self.channel

        appeared_in = self.appeared_in

        earned = self.earned

        earned_value = []
        for earned_value_item_data in self.earned_value:
            earned_value_item = earned_value_item_data.to_dict()
            earned_value.append(earned_value_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel": channel,
                "appeared_in": appeared_in,
                "earned": earned,
                "earned_value": earned_value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item_channels_item_earned_value_item import (
            GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItemChannelsItemEarnedValueItem,
        )

        d = dict(src_dict)
        channel = d.pop("channel")

        appeared_in = d.pop("appeared_in")

        earned = d.pop("earned")

        earned_value = []
        _earned_value = d.pop("earned_value")
        for earned_value_item_data in _earned_value:
            earned_value_item = GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItemChannelsItemEarnedValueItem.from_dict(
                earned_value_item_data
            )

            earned_value.append(earned_value_item)

        get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item_channels_item = cls(
            channel=channel,
            appeared_in=appeared_in,
            earned=earned,
            earned_value=earned_value,
        )

        get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item_channels_item.additional_properties = d
        return get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item_channels_item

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
