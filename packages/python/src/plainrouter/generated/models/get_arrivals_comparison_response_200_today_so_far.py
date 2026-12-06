from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetArrivalsComparisonResponse200TodaySoFar")


@_attrs_define
class GetArrivalsComparisonResponse200TodaySoFar:
    """
    Attributes:
        value (int | None):
        suppressed (bool):
        display (str):
        availability (str | Unset):
    """

    value: int | None
    suppressed: bool
    display: str
    availability: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        value: int | None
        value = self.value

        suppressed = self.suppressed

        display = self.display

        availability = self.availability

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "value": value,
                "suppressed": suppressed,
                "display": display,
            }
        )
        if availability is not UNSET:
            field_dict["availability"] = availability

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_value(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        value = _parse_value(d.pop("value"))

        suppressed = d.pop("suppressed")

        display = d.pop("display")

        availability = d.pop("availability", UNSET)

        get_arrivals_comparison_response_200_today_so_far = cls(
            value=value,
            suppressed=suppressed,
            display=display,
            availability=availability,
        )

        get_arrivals_comparison_response_200_today_so_far.additional_properties = d
        return get_arrivals_comparison_response_200_today_so_far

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
