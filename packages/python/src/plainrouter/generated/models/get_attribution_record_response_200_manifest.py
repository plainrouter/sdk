from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_attribution_record_response_200_manifest_document import (
    GetAttributionRecordResponse200ManifestDocument,
)

if TYPE_CHECKING:
    from ..models.get_attribution_record_response_200_manifest_range import GetAttributionRecordResponse200ManifestRange
    from ..models.get_attribution_record_response_200_manifest_sections import (
        GetAttributionRecordResponse200ManifestSections,
    )


T = TypeVar("T", bound="GetAttributionRecordResponse200Manifest")


@_attrs_define
class GetAttributionRecordResponse200Manifest:
    """
    Attributes:
        document (GetAttributionRecordResponse200ManifestDocument):
        version (int):
        generated_at (datetime.datetime):
        workspace_id (int):
        range_ (GetAttributionRecordResponse200ManifestRange):
        basis (str): One sentence on what the sections are and how counted and Meta lines differ.
        hash_ (str): How each sha256 is computed, so a reader of the file can check it.
        sections (GetAttributionRecordResponse200ManifestSections): One entry for each section that follows, in file
            order.
    """

    document: GetAttributionRecordResponse200ManifestDocument
    version: int
    generated_at: datetime.datetime
    workspace_id: int
    range_: GetAttributionRecordResponse200ManifestRange
    basis: str
    hash_: str
    sections: GetAttributionRecordResponse200ManifestSections
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        document = self.document.value

        version = self.version

        generated_at = self.generated_at.isoformat()

        workspace_id = self.workspace_id

        range_ = self.range_.to_dict()

        basis = self.basis

        hash_ = self.hash_

        sections = self.sections.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "document": document,
                "version": version,
                "generated_at": generated_at,
                "workspace_id": workspace_id,
                "range": range_,
                "basis": basis,
                "hash": hash_,
                "sections": sections,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_attribution_record_response_200_manifest_range import (
            GetAttributionRecordResponse200ManifestRange,
        )
        from ..models.get_attribution_record_response_200_manifest_sections import (
            GetAttributionRecordResponse200ManifestSections,
        )

        d = dict(src_dict)
        document = GetAttributionRecordResponse200ManifestDocument(d.pop("document"))

        version = d.pop("version")

        generated_at = datetime.datetime.fromisoformat(d.pop("generated_at"))

        workspace_id = d.pop("workspace_id")

        range_ = GetAttributionRecordResponse200ManifestRange.from_dict(d.pop("range"))

        basis = d.pop("basis")

        hash_ = d.pop("hash")

        sections = GetAttributionRecordResponse200ManifestSections.from_dict(d.pop("sections"))

        get_attribution_record_response_200_manifest = cls(
            document=document,
            version=version,
            generated_at=generated_at,
            workspace_id=workspace_id,
            range_=range_,
            basis=basis,
            hash_=hash_,
            sections=sections,
        )

        get_attribution_record_response_200_manifest.additional_properties = d
        return get_attribution_record_response_200_manifest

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
