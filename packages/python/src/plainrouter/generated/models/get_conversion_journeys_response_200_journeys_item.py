from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_conversion_journeys_response_200_journeys_item_touches_item import (
        GetConversionJourneysResponse200JourneysItemTouchesItem,
    )


T = TypeVar("T", bound="GetConversionJourneysResponse200JourneysItem")


@_attrs_define
class GetConversionJourneysResponse200JourneysItem:
    """
    Attributes:
        converted_at (str):
        kind (str):
        value (None | str):
        currency (None | str):
        touches (list[GetConversionJourneysResponse200JourneysItemTouchesItem]):
    """

    converted_at: str
    kind: str
    value: None | str
    currency: None | str
    touches: list[GetConversionJourneysResponse200JourneysItemTouchesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        converted_at = self.converted_at

        kind = self.kind

        value: None | str
        value = self.value

        currency: None | str
        currency = self.currency

        touches = []
        for touches_item_data in self.touches:
            touches_item = touches_item_data.to_dict()
            touches.append(touches_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "converted_at": converted_at,
                "kind": kind,
                "value": value,
                "currency": currency,
                "touches": touches,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_conversion_journeys_response_200_journeys_item_touches_item import (
            GetConversionJourneysResponse200JourneysItemTouchesItem,
        )

        d = dict(src_dict)
        converted_at = d.pop("converted_at")

        kind = d.pop("kind")

        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        touches = []
        _touches = d.pop("touches")
        for touches_item_data in _touches:
            touches_item = GetConversionJourneysResponse200JourneysItemTouchesItem.from_dict(touches_item_data)

            touches.append(touches_item)

        get_conversion_journeys_response_200_journeys_item = cls(
            converted_at=converted_at,
            kind=kind,
            value=value,
            currency=currency,
            touches=touches,
        )

        get_conversion_journeys_response_200_journeys_item.additional_properties = d
        return get_conversion_journeys_response_200_journeys_item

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
