from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_inventory_metrics_response_200_activities_item_source import (
    GetInventoryMetricsResponse200ActivitiesItemSource,
)

if TYPE_CHECKING:
    from ..models.get_inventory_metrics_response_200_activities_item_object import (
        GetInventoryMetricsResponse200ActivitiesItemObject,
    )
    from ..models.get_inventory_metrics_response_200_activities_item_summary import (
        GetInventoryMetricsResponse200ActivitiesItemSummary,
    )


T = TypeVar("T", bound="GetInventoryMetricsResponse200ActivitiesItem")


@_attrs_define
class GetInventoryMetricsResponse200ActivitiesItem:
    """
    Attributes:
        event_time (str):
        object_ (GetInventoryMetricsResponse200ActivitiesItemObject):
        event_type (str):
        translated_event_type (None | str):
        source (GetInventoryMetricsResponse200ActivitiesItemSource):
        application_name (None | str):
        actor_name (None | str):
        action_receipt_id (None | str):
        receipt_missing (bool):
        summary (GetInventoryMetricsResponse200ActivitiesItemSummary):
    """

    event_time: str
    object_: GetInventoryMetricsResponse200ActivitiesItemObject
    event_type: str
    translated_event_type: None | str
    source: GetInventoryMetricsResponse200ActivitiesItemSource
    application_name: None | str
    actor_name: None | str
    action_receipt_id: None | str
    receipt_missing: bool
    summary: GetInventoryMetricsResponse200ActivitiesItemSummary
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        event_time = self.event_time

        object_ = self.object_.to_dict()

        event_type = self.event_type

        translated_event_type: None | str
        translated_event_type = self.translated_event_type

        source = self.source.value

        application_name: None | str
        application_name = self.application_name

        actor_name: None | str
        actor_name = self.actor_name

        action_receipt_id: None | str
        action_receipt_id = self.action_receipt_id

        receipt_missing = self.receipt_missing

        summary = self.summary.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "event_time": event_time,
                "object": object_,
                "event_type": event_type,
                "translated_event_type": translated_event_type,
                "source": source,
                "application_name": application_name,
                "actor_name": actor_name,
                "action_receipt_id": action_receipt_id,
                "receipt_missing": receipt_missing,
                "summary": summary,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_inventory_metrics_response_200_activities_item_object import (
            GetInventoryMetricsResponse200ActivitiesItemObject,
        )
        from ..models.get_inventory_metrics_response_200_activities_item_summary import (
            GetInventoryMetricsResponse200ActivitiesItemSummary,
        )

        d = dict(src_dict)
        event_time = d.pop("event_time")

        object_ = GetInventoryMetricsResponse200ActivitiesItemObject.from_dict(d.pop("object"))

        event_type = d.pop("event_type")

        def _parse_translated_event_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        translated_event_type = _parse_translated_event_type(d.pop("translated_event_type"))

        source = GetInventoryMetricsResponse200ActivitiesItemSource(d.pop("source"))

        def _parse_application_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        application_name = _parse_application_name(d.pop("application_name"))

        def _parse_actor_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        actor_name = _parse_actor_name(d.pop("actor_name"))

        def _parse_action_receipt_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        action_receipt_id = _parse_action_receipt_id(d.pop("action_receipt_id"))

        receipt_missing = d.pop("receipt_missing")

        summary = GetInventoryMetricsResponse200ActivitiesItemSummary.from_dict(d.pop("summary"))

        get_inventory_metrics_response_200_activities_item = cls(
            event_time=event_time,
            object_=object_,
            event_type=event_type,
            translated_event_type=translated_event_type,
            source=source,
            application_name=application_name,
            actor_name=actor_name,
            action_receipt_id=action_receipt_id,
            receipt_missing=receipt_missing,
            summary=summary,
        )

        get_inventory_metrics_response_200_activities_item.additional_properties = d
        return get_inventory_metrics_response_200_activities_item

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
