from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_attribution_record_response_200_manifest_sections_additional_property_covers_type_0 import (
        GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyCoversType0,
    )
    from ..models.get_attribution_record_response_200_manifest_sections_additional_property_rows import (
        GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyRows,
    )


T = TypeVar("T", bound="GetAttributionRecordResponse200ManifestSectionsAdditionalProperty")


@_attrs_define
class GetAttributionRecordResponse200ManifestSectionsAdditionalProperty:
    """
    Attributes:
        timezone (str): The time zone the section used for the range.
        rows (GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyRows): Row counts by list name.
        sha256 (str): SHA-256 of the section as compact JSON with object keys sorted, lists kept in order, slashes
            unescaped and non-ASCII characters escaped.
        covers (GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyCoversType0 | None | Unset): Arrivals
            only: the days its fixed trailing window holds, which can lie partly or wholly outside the range; null when no
            window could be read.
    """

    timezone: str
    rows: GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyRows
    sha256: str
    covers: GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyCoversType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_attribution_record_response_200_manifest_sections_additional_property_covers_type_0 import (
            GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyCoversType0,
        )

        timezone = self.timezone

        rows = self.rows.to_dict()

        sha256 = self.sha256

        covers: dict[str, Any] | None | Unset
        if isinstance(self.covers, Unset):
            covers = UNSET
        elif isinstance(self.covers, GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyCoversType0):
            covers = self.covers.to_dict()
        else:
            covers = self.covers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "timezone": timezone,
                "rows": rows,
                "sha256": sha256,
            }
        )
        if covers is not UNSET:
            field_dict["covers"] = covers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_attribution_record_response_200_manifest_sections_additional_property_covers_type_0 import (
            GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyCoversType0,
        )
        from ..models.get_attribution_record_response_200_manifest_sections_additional_property_rows import (
            GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyRows,
        )

        d = dict(src_dict)
        timezone = d.pop("timezone")

        rows = GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyRows.from_dict(d.pop("rows"))

        sha256 = d.pop("sha256")

        def _parse_covers(
            data: object,
        ) -> GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyCoversType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                covers_type_0 = GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyCoversType0.from_dict(
                    data
                )

                return covers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetAttributionRecordResponse200ManifestSectionsAdditionalPropertyCoversType0 | None | Unset, data
            )

        covers = _parse_covers(d.pop("covers", UNSET))

        get_attribution_record_response_200_manifest_sections_additional_property = cls(
            timezone=timezone,
            rows=rows,
            sha256=sha256,
            covers=covers,
        )

        get_attribution_record_response_200_manifest_sections_additional_property.additional_properties = d
        return get_attribution_record_response_200_manifest_sections_additional_property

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
