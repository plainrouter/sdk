from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.action_copy_result_automation import ActionCopyResultAutomation
    from ..models.action_copy_result_compensation_type_0 import ActionCopyResultCompensationType0
    from ..models.action_copy_result_expected_counts import ActionCopyResultExpectedCounts
    from ..models.action_copy_result_id_map_item import ActionCopyResultIdMapItem
    from ..models.action_copy_result_objects_item import ActionCopyResultObjectsItem
    from ..models.action_copy_result_observed_counts import ActionCopyResultObservedCounts
    from ..models.action_copy_result_pause_repairs_item import ActionCopyResultPauseRepairsItem
    from ..models.action_copy_result_reconciliation_type_0 import ActionCopyResultReconciliationType0


T = TypeVar("T", bound="ActionCopyResult")


@_attrs_define
class ActionCopyResult:
    """
    Attributes:
        source_root_id (str):
        new_root_id (None | str):
        id_map (list[ActionCopyResultIdMapItem]):
        expected_counts (ActionCopyResultExpectedCounts):
        observed_counts (ActionCopyResultObservedCounts):
        objects (list[ActionCopyResultObjectsItem]):
        compensation (ActionCopyResultCompensationType0 | None):
        reconciliation (ActionCopyResultReconciliationType0 | None):
        complete (bool):
        all_paused (bool):
        reconciled (bool):
        pause_repairs (list[ActionCopyResultPauseRepairsItem]):
        automation (ActionCopyResultAutomation | Unset): Present on automation-proposed schema 5 copies; older schema 5
            receipts remain valid without this additive link.
    """

    source_root_id: str
    new_root_id: None | str
    id_map: list[ActionCopyResultIdMapItem]
    expected_counts: ActionCopyResultExpectedCounts
    observed_counts: ActionCopyResultObservedCounts
    objects: list[ActionCopyResultObjectsItem]
    compensation: ActionCopyResultCompensationType0 | None
    reconciliation: ActionCopyResultReconciliationType0 | None
    complete: bool
    all_paused: bool
    reconciled: bool
    pause_repairs: list[ActionCopyResultPauseRepairsItem]
    automation: ActionCopyResultAutomation | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.action_copy_result_compensation_type_0 import ActionCopyResultCompensationType0
        from ..models.action_copy_result_reconciliation_type_0 import ActionCopyResultReconciliationType0

        source_root_id = self.source_root_id

        new_root_id: None | str
        new_root_id = self.new_root_id

        id_map = []
        for id_map_item_data in self.id_map:
            id_map_item = id_map_item_data.to_dict()
            id_map.append(id_map_item)

        expected_counts = self.expected_counts.to_dict()

        observed_counts = self.observed_counts.to_dict()

        objects = []
        for objects_item_data in self.objects:
            objects_item = objects_item_data.to_dict()
            objects.append(objects_item)

        compensation: dict[str, Any] | None
        if isinstance(self.compensation, ActionCopyResultCompensationType0):
            compensation = self.compensation.to_dict()
        else:
            compensation = self.compensation

        reconciliation: dict[str, Any] | None
        if isinstance(self.reconciliation, ActionCopyResultReconciliationType0):
            reconciliation = self.reconciliation.to_dict()
        else:
            reconciliation = self.reconciliation

        complete = self.complete

        all_paused = self.all_paused

        reconciled = self.reconciled

        pause_repairs = []
        for pause_repairs_item_data in self.pause_repairs:
            pause_repairs_item = pause_repairs_item_data.to_dict()
            pause_repairs.append(pause_repairs_item)

        automation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.automation, Unset):
            automation = self.automation.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source_root_id": source_root_id,
                "new_root_id": new_root_id,
                "id_map": id_map,
                "expected_counts": expected_counts,
                "observed_counts": observed_counts,
                "objects": objects,
                "compensation": compensation,
                "reconciliation": reconciliation,
                "complete": complete,
                "all_paused": all_paused,
                "reconciled": reconciled,
                "pause_repairs": pause_repairs,
            }
        )
        if automation is not UNSET:
            field_dict["automation"] = automation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.action_copy_result_automation import ActionCopyResultAutomation
        from ..models.action_copy_result_compensation_type_0 import ActionCopyResultCompensationType0
        from ..models.action_copy_result_expected_counts import ActionCopyResultExpectedCounts
        from ..models.action_copy_result_id_map_item import ActionCopyResultIdMapItem
        from ..models.action_copy_result_objects_item import ActionCopyResultObjectsItem
        from ..models.action_copy_result_observed_counts import ActionCopyResultObservedCounts
        from ..models.action_copy_result_pause_repairs_item import ActionCopyResultPauseRepairsItem
        from ..models.action_copy_result_reconciliation_type_0 import ActionCopyResultReconciliationType0

        d = dict(src_dict)
        source_root_id = d.pop("source_root_id")

        def _parse_new_root_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        new_root_id = _parse_new_root_id(d.pop("new_root_id"))

        id_map = []
        _id_map = d.pop("id_map")
        for id_map_item_data in _id_map:
            id_map_item = ActionCopyResultIdMapItem.from_dict(id_map_item_data)

            id_map.append(id_map_item)

        expected_counts = ActionCopyResultExpectedCounts.from_dict(d.pop("expected_counts"))

        observed_counts = ActionCopyResultObservedCounts.from_dict(d.pop("observed_counts"))

        objects = []
        _objects = d.pop("objects")
        for objects_item_data in _objects:
            objects_item = ActionCopyResultObjectsItem.from_dict(objects_item_data)

            objects.append(objects_item)

        def _parse_compensation(data: object) -> ActionCopyResultCompensationType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                compensation_type_0 = ActionCopyResultCompensationType0.from_dict(data)

                return compensation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActionCopyResultCompensationType0 | None, data)

        compensation = _parse_compensation(d.pop("compensation"))

        def _parse_reconciliation(data: object) -> ActionCopyResultReconciliationType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reconciliation_type_0 = ActionCopyResultReconciliationType0.from_dict(data)

                return reconciliation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActionCopyResultReconciliationType0 | None, data)

        reconciliation = _parse_reconciliation(d.pop("reconciliation"))

        complete = d.pop("complete")

        all_paused = d.pop("all_paused")

        reconciled = d.pop("reconciled")

        pause_repairs = []
        _pause_repairs = d.pop("pause_repairs")
        for pause_repairs_item_data in _pause_repairs:
            pause_repairs_item = ActionCopyResultPauseRepairsItem.from_dict(pause_repairs_item_data)

            pause_repairs.append(pause_repairs_item)

        _automation = d.pop("automation", UNSET)
        automation: ActionCopyResultAutomation | Unset
        if isinstance(_automation, Unset):
            automation = UNSET
        else:
            automation = ActionCopyResultAutomation.from_dict(_automation)

        action_copy_result = cls(
            source_root_id=source_root_id,
            new_root_id=new_root_id,
            id_map=id_map,
            expected_counts=expected_counts,
            observed_counts=observed_counts,
            objects=objects,
            compensation=compensation,
            reconciliation=reconciliation,
            complete=complete,
            all_paused=all_paused,
            reconciled=reconciled,
            pause_repairs=pause_repairs,
            automation=automation,
        )

        action_copy_result.additional_properties = d
        return action_copy_result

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
