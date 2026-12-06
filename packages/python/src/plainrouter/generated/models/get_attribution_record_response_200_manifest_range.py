from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetAttributionRecordResponse200ManifestRange")


@_attrs_define
class GetAttributionRecordResponse200ManifestRange:
    """
    Attributes:
        from_ (datetime.date):
        to (datetime.date):
        timezone (str):
        from_utc (datetime.datetime):
        until_utc (datetime.datetime): The first instant after the range.
    """

    from_: datetime.date
    to: datetime.date
    timezone: str
    from_utc: datetime.datetime
    until_utc: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        timezone = self.timezone

        from_utc = self.from_utc.isoformat()

        until_utc = self.until_utc.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "from": from_,
                "to": to,
                "timezone": timezone,
                "from_utc": from_utc,
                "until_utc": until_utc,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_ = datetime.date.fromisoformat(d.pop("from"))

        to = datetime.date.fromisoformat(d.pop("to"))

        timezone = d.pop("timezone")

        from_utc = datetime.datetime.fromisoformat(d.pop("from_utc"))

        until_utc = datetime.datetime.fromisoformat(d.pop("until_utc"))

        get_attribution_record_response_200_manifest_range = cls(
            from_=from_,
            to=to,
            timezone=timezone,
            from_utc=from_utc,
            until_utc=until_utc,
        )

        get_attribution_record_response_200_manifest_range.additional_properties = d
        return get_attribution_record_response_200_manifest_range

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
