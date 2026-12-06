from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.creative_url_import_read_import import CreativeUrlImportReadImport


T = TypeVar("T", bound="CreativeUrlImportRead")


@_attrs_define
class CreativeUrlImportRead:
    """
    Attributes:
        import_ (CreativeUrlImportReadImport):
    """

    import_: CreativeUrlImportReadImport
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        import_ = self.import_.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "import": import_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creative_url_import_read_import import CreativeUrlImportReadImport

        d = dict(src_dict)
        import_ = CreativeUrlImportReadImport.from_dict(d.pop("import"))

        creative_url_import_read = cls(
            import_=import_,
        )

        creative_url_import_read.additional_properties = d
        return creative_url_import_read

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
