from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_attribution_record_response_200_manifest_sections_additional_property import (
        GetAttributionRecordResponse200ManifestSectionsAdditionalProperty,
    )


T = TypeVar("T", bound="GetAttributionRecordResponse200ManifestSections")


@_attrs_define
class GetAttributionRecordResponse200ManifestSections:
    """One entry for each section that follows, in file order."""

    additional_properties: dict[str, GetAttributionRecordResponse200ManifestSectionsAdditionalProperty] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_attribution_record_response_200_manifest_sections_additional_property import (
            GetAttributionRecordResponse200ManifestSectionsAdditionalProperty,
        )

        d = dict(src_dict)
        get_attribution_record_response_200_manifest_sections = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = GetAttributionRecordResponse200ManifestSectionsAdditionalProperty.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        get_attribution_record_response_200_manifest_sections.additional_properties = additional_properties
        return get_attribution_record_response_200_manifest_sections

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> GetAttributionRecordResponse200ManifestSectionsAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: GetAttributionRecordResponse200ManifestSectionsAdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
