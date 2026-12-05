from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item_channels_item import (
        GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItemChannelsItem,
    )


T = TypeVar("T", bound="GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItem")


@_attrs_define
class GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItem:
    """
    Attributes:
        kind (str):
        conversions (int):
        unattributed (int):
        channels (list[GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItemChannelsItem]):
    """

    kind: str
    conversions: int
    unattributed: int
    channels: list[GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItemChannelsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        conversions = self.conversions

        unattributed = self.unattributed

        channels = []
        for channels_item_data in self.channels:
            channels_item = channels_item_data.to_dict()
            channels.append(channels_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "conversions": conversions,
                "unattributed": unattributed,
                "channels": channels,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item_channels_item import (
            GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItemChannelsItem,
        )

        d = dict(src_dict)
        kind = d.pop("kind")

        conversions = d.pop("conversions")

        unattributed = d.pop("unattributed")

        channels = []
        _channels = d.pop("channels")
        for channels_item_data in _channels:
            channels_item = GetMonthlyStatementsResponse200StatementsItemCountedJourneysKindsItemChannelsItem.from_dict(
                channels_item_data
            )

            channels.append(channels_item)

        get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item = cls(
            kind=kind,
            conversions=conversions,
            unattributed=unattributed,
            channels=channels,
        )

        get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item.additional_properties = d
        return get_monthly_statements_response_200_statements_item_counted_journeys_kinds_item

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
