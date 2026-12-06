from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.action_copy_result_pause_repairs_item_level import ActionCopyResultPauseRepairsItemLevel

T = TypeVar("T", bound="ActionCopyResultPauseRepairsItem")


@_attrs_define
class ActionCopyResultPauseRepairsItem:
    """
    Attributes:
        id (str):
        level (ActionCopyResultPauseRepairsItemLevel):
        attempted (bool):
        accepted (bool):
        verified (bool):
    """

    id: str
    level: ActionCopyResultPauseRepairsItemLevel
    attempted: bool
    accepted: bool
    verified: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        level = self.level.value

        attempted = self.attempted

        accepted = self.accepted

        verified = self.verified

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "level": level,
                "attempted": attempted,
                "accepted": accepted,
                "verified": verified,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        level = ActionCopyResultPauseRepairsItemLevel(d.pop("level"))

        attempted = d.pop("attempted")

        accepted = d.pop("accepted")

        verified = d.pop("verified")

        action_copy_result_pause_repairs_item = cls(
            id=id,
            level=level,
            attempted=attempted,
            accepted=accepted,
            verified=verified,
        )

        action_copy_result_pause_repairs_item.additional_properties = d
        return action_copy_result_pause_repairs_item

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
