from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.action_copy_result_objects_item_configured_status import ActionCopyResultObjectsItemConfiguredStatus
from ..models.action_copy_result_objects_item_level import ActionCopyResultObjectsItemLevel

T = TypeVar("T", bound="ActionCopyResultObjectsItem")


@_attrs_define
class ActionCopyResultObjectsItem:
    """
    Attributes:
        level (ActionCopyResultObjectsItemLevel):
        id (str):
        configured_status (ActionCopyResultObjectsItemConfiguredStatus):
        effective_status (None | str):
    """

    level: ActionCopyResultObjectsItemLevel
    id: str
    configured_status: ActionCopyResultObjectsItemConfiguredStatus
    effective_status: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        level = self.level.value

        id = self.id

        configured_status = self.configured_status.value

        effective_status: None | str
        effective_status = self.effective_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "level": level,
                "id": id,
                "configured_status": configured_status,
                "effective_status": effective_status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        level = ActionCopyResultObjectsItemLevel(d.pop("level"))

        id = d.pop("id")

        configured_status = ActionCopyResultObjectsItemConfiguredStatus(d.pop("configured_status"))

        def _parse_effective_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        effective_status = _parse_effective_status(d.pop("effective_status"))

        action_copy_result_objects_item = cls(
            level=level,
            id=id,
            configured_status=configured_status,
            effective_status=effective_status,
        )

        action_copy_result_objects_item.additional_properties = d
        return action_copy_result_objects_item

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
