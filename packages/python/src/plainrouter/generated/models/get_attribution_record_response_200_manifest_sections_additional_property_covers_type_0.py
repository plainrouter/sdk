from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyCoversType0")


@_attrs_define
class GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyCoversType0:
    """Arrivals only: the days its fixed trailing window holds, which can lie partly or wholly outside the range; null when
    no window could be read.

        Attributes:
            from_ (datetime.date):
            to (datetime.date):
    """

    from_: datetime.date
    to: datetime.date
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "from": from_,
                "to": to,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_ = datetime.date.fromisoformat(d.pop("from"))

        to = datetime.date.fromisoformat(d.pop("to"))

        get_attribution_record_response_200_manifest_sections_additional_property_covers_type_0 = cls(
            from_=from_,
            to=to,
        )

        get_attribution_record_response_200_manifest_sections_additional_property_covers_type_0.additional_properties = d
        return get_attribution_record_response_200_manifest_sections_additional_property_covers_type_0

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
