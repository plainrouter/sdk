from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.action_copy_result_id_map_item_level import ActionCopyResultIdMapItemLevel

T = TypeVar("T", bound="ActionCopyResultIdMapItem")


@_attrs_define
class ActionCopyResultIdMapItem:
    """
    Attributes:
        level (ActionCopyResultIdMapItemLevel):
        source_id (None | str):
        copied_id (str):
    """

    level: ActionCopyResultIdMapItemLevel
    source_id: None | str
    copied_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        level = self.level.value

        source_id: None | str
        source_id = self.source_id

        copied_id = self.copied_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "level": level,
                "source_id": source_id,
                "copied_id": copied_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        level = ActionCopyResultIdMapItemLevel(d.pop("level"))

        def _parse_source_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source_id = _parse_source_id(d.pop("source_id"))

        copied_id = d.pop("copied_id")

        action_copy_result_id_map_item = cls(
            level=level,
            source_id=source_id,
            copied_id=copied_id,
        )

        action_copy_result_id_map_item.additional_properties = d
        return action_copy_result_id_map_item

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
