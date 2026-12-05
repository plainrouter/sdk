from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ActionCopyResultAutomation")


@_attrs_define
class ActionCopyResultAutomation:
    """Present on automation-proposed schema 5 copies; older schema 5 receipts remain valid without this additive link.

    Attributes:
        automation_id (str):
        run_id (str):
        revision_id (str):
        copy_index (int):
    """

    automation_id: str
    run_id: str
    revision_id: str
    copy_index: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        automation_id = self.automation_id

        run_id = self.run_id

        revision_id = self.revision_id

        copy_index = self.copy_index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "automation_id": automation_id,
                "run_id": run_id,
                "revision_id": revision_id,
                "copy_index": copy_index,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        automation_id = d.pop("automation_id")

        run_id = d.pop("run_id")

        revision_id = d.pop("revision_id")

        copy_index = d.pop("copy_index")

        action_copy_result_automation = cls(
            automation_id=automation_id,
            run_id=run_id,
            revision_id=revision_id,
            copy_index=copy_index,
        )

        action_copy_result_automation.additional_properties = d
        return action_copy_result_automation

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
