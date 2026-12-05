from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetArrivalsComparisonResponse200Period")


@_attrs_define
class GetArrivalsComparisonResponse200Period:
    """
    Attributes:
        days (int):
        since (str):
        until (str):
        timezone (str):
        day_start_utc_inclusive (str):
        day_end_utc_exclusive (str):
        ledger_start_utc_inclusive (str):
        ledger_end_utc_exclusive (str):
        today_start_utc_inclusive (str):
    """

    days: int
    since: str
    until: str
    timezone: str
    day_start_utc_inclusive: str
    day_end_utc_exclusive: str
    ledger_start_utc_inclusive: str
    ledger_end_utc_exclusive: str
    today_start_utc_inclusive: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        days = self.days

        since = self.since

        until = self.until

        timezone = self.timezone

        day_start_utc_inclusive = self.day_start_utc_inclusive

        day_end_utc_exclusive = self.day_end_utc_exclusive

        ledger_start_utc_inclusive = self.ledger_start_utc_inclusive

        ledger_end_utc_exclusive = self.ledger_end_utc_exclusive

        today_start_utc_inclusive = self.today_start_utc_inclusive

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "days": days,
                "since": since,
                "until": until,
                "timezone": timezone,
                "day_start_utc_inclusive": day_start_utc_inclusive,
                "day_end_utc_exclusive": day_end_utc_exclusive,
                "ledger_start_utc_inclusive": ledger_start_utc_inclusive,
                "ledger_end_utc_exclusive": ledger_end_utc_exclusive,
                "today_start_utc_inclusive": today_start_utc_inclusive,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        days = d.pop("days")

        since = d.pop("since")

        until = d.pop("until")

        timezone = d.pop("timezone")

        day_start_utc_inclusive = d.pop("day_start_utc_inclusive")

        day_end_utc_exclusive = d.pop("day_end_utc_exclusive")

        ledger_start_utc_inclusive = d.pop("ledger_start_utc_inclusive")

        ledger_end_utc_exclusive = d.pop("ledger_end_utc_exclusive")

        today_start_utc_inclusive = d.pop("today_start_utc_inclusive")

        get_arrivals_comparison_response_200_period = cls(
            days=days,
            since=since,
            until=until,
            timezone=timezone,
            day_start_utc_inclusive=day_start_utc_inclusive,
            day_end_utc_exclusive=day_end_utc_exclusive,
            ledger_start_utc_inclusive=ledger_start_utc_inclusive,
            ledger_end_utc_exclusive=ledger_end_utc_exclusive,
            today_start_utc_inclusive=today_start_utc_inclusive,
        )

        get_arrivals_comparison_response_200_period.additional_properties = d
        return get_arrivals_comparison_response_200_period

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
