from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_inventory_metrics_response_200_account import GetInventoryMetricsResponse200Account
    from ..models.get_inventory_metrics_response_200_activities_item import GetInventoryMetricsResponse200ActivitiesItem
    from ..models.get_inventory_metrics_response_200_activity_history_type_0 import (
        GetInventoryMetricsResponse200ActivityHistoryType0,
    )
    from ..models.get_inventory_metrics_response_200_changes_item import GetInventoryMetricsResponse200ChangesItem
    from ..models.get_inventory_metrics_response_200_coverage import GetInventoryMetricsResponse200Coverage
    from ..models.get_inventory_metrics_response_200_effective_range_type_0 import (
        GetInventoryMetricsResponse200EffectiveRangeType0,
    )
    from ..models.get_inventory_metrics_response_200_metrics_item import GetInventoryMetricsResponse200MetricsItem
    from ..models.get_inventory_metrics_response_200_object_metrics_item import (
        GetInventoryMetricsResponse200ObjectMetricsItem,
    )
    from ..models.get_inventory_metrics_response_200_pagination import GetInventoryMetricsResponse200Pagination
    from ..models.get_inventory_metrics_response_200_revisions import GetInventoryMetricsResponse200Revisions
    from ..models.get_inventory_metrics_response_200_staleness import GetInventoryMetricsResponse200Staleness
    from ..models.get_inventory_metrics_response_200_sync import GetInventoryMetricsResponse200Sync


T = TypeVar("T", bound="GetInventoryMetricsResponse200")


@_attrs_define
class GetInventoryMetricsResponse200:
    """
    Attributes:
        coverage (GetInventoryMetricsResponse200Coverage): The same Attribution coverage block as MCP, with account-
            local YYYY-MM-DD dates, nulls with reasons, capped unread dates and their count, Meta activity gaps, and a
            separate seven-complete-day spend window; its account and other uncovered read accounts are explicit, and
            revenue starts are limited to retention; null basis points mean unknown.
        basis_note (str):
        account (GetInventoryMetricsResponse200Account):
        sync (GetInventoryMetricsResponse200Sync):
        staleness (GetInventoryMetricsResponse200Staleness):
        metrics (list[GetInventoryMetricsResponse200MetricsItem]):
        changes (list[GetInventoryMetricsResponse200ChangesItem]):
        activities (list[GetInventoryMetricsResponse200ActivitiesItem]):
        activity_history (GetInventoryMetricsResponse200ActivityHistoryType0 | None):
        effective_range (GetInventoryMetricsResponse200EffectiveRangeType0 | None):
        object_metrics (list[GetInventoryMetricsResponse200ObjectMetricsItem]):
        unmatched_arrivals (int | None):
        revisions (GetInventoryMetricsResponse200Revisions | Unset): Only with include_revisions; the same block as MCP.
            What Meta changed on days already read in full, newest first: one row each time a later read changed the account
            totals of a day whose earlier read was made after next local midnight plus ten minutes. Dates are account-local
            YYYY-MM-DD, times ISO 8601 UTC, spend and purchase_value decimal strings in major units of account_currency. A
            day still filling up, a first read and an unchanged read are never listed. Changes made before Plainrouter began
            recording them are not listed. revised_at and previous_read_at are when each read started; when an older read
            finishes after a newer one, revised_at is earlier than previous_read_at, and that row and the next one for the
            day reflect the late read, not a change by Meta. At most 100 rows and never more than the page has room for,
            with the full count; object filters and the cursor do not apply.
        pagination (GetInventoryMetricsResponse200Pagination | Unset):
        next_cursor (None | str | Unset):
    """

    coverage: GetInventoryMetricsResponse200Coverage
    basis_note: str
    account: GetInventoryMetricsResponse200Account
    sync: GetInventoryMetricsResponse200Sync
    staleness: GetInventoryMetricsResponse200Staleness
    metrics: list[GetInventoryMetricsResponse200MetricsItem]
    changes: list[GetInventoryMetricsResponse200ChangesItem]
    activities: list[GetInventoryMetricsResponse200ActivitiesItem]
    activity_history: GetInventoryMetricsResponse200ActivityHistoryType0 | None
    effective_range: GetInventoryMetricsResponse200EffectiveRangeType0 | None
    object_metrics: list[GetInventoryMetricsResponse200ObjectMetricsItem]
    unmatched_arrivals: int | None
    revisions: GetInventoryMetricsResponse200Revisions | Unset = UNSET
    pagination: GetInventoryMetricsResponse200Pagination | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_inventory_metrics_response_200_activity_history_type_0 import (
            GetInventoryMetricsResponse200ActivityHistoryType0,
        )
        from ..models.get_inventory_metrics_response_200_effective_range_type_0 import (
            GetInventoryMetricsResponse200EffectiveRangeType0,
        )

        coverage = self.coverage.to_dict()

        basis_note = self.basis_note

        account = self.account.to_dict()

        sync = self.sync.to_dict()

        staleness = self.staleness.to_dict()

        metrics = []
        for metrics_item_data in self.metrics:
            metrics_item = metrics_item_data.to_dict()
            metrics.append(metrics_item)

        changes = []
        for changes_item_data in self.changes:
            changes_item = changes_item_data.to_dict()
            changes.append(changes_item)

        activities = []
        for activities_item_data in self.activities:
            activities_item = activities_item_data.to_dict()
            activities.append(activities_item)

        activity_history: dict[str, Any] | None
        if isinstance(self.activity_history, GetInventoryMetricsResponse200ActivityHistoryType0):
            activity_history = self.activity_history.to_dict()
        else:
            activity_history = self.activity_history

        effective_range: dict[str, Any] | None
        if isinstance(self.effective_range, GetInventoryMetricsResponse200EffectiveRangeType0):
            effective_range = self.effective_range.to_dict()
        else:
            effective_range = self.effective_range

        object_metrics = []
        for object_metrics_item_data in self.object_metrics:
            object_metrics_item = object_metrics_item_data.to_dict()
            object_metrics.append(object_metrics_item)

        unmatched_arrivals: int | None
        unmatched_arrivals = self.unmatched_arrivals

        revisions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.revisions, Unset):
            revisions = self.revisions.to_dict()

        pagination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "coverage": coverage,
                "basis_note": basis_note,
                "account": account,
                "sync": sync,
                "staleness": staleness,
                "metrics": metrics,
                "changes": changes,
                "activities": activities,
                "activity_history": activity_history,
                "effective_range": effective_range,
                "object_metrics": object_metrics,
                "unmatched_arrivals": unmatched_arrivals,
            }
        )
        if revisions is not UNSET:
            field_dict["revisions"] = revisions
        if pagination is not UNSET:
            field_dict["pagination"] = pagination
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_inventory_metrics_response_200_account import GetInventoryMetricsResponse200Account
        from ..models.get_inventory_metrics_response_200_activities_item import (
            GetInventoryMetricsResponse200ActivitiesItem,
        )
        from ..models.get_inventory_metrics_response_200_activity_history_type_0 import (
            GetInventoryMetricsResponse200ActivityHistoryType0,
        )
        from ..models.get_inventory_metrics_response_200_changes_item import GetInventoryMetricsResponse200ChangesItem
        from ..models.get_inventory_metrics_response_200_coverage import GetInventoryMetricsResponse200Coverage
        from ..models.get_inventory_metrics_response_200_effective_range_type_0 import (
            GetInventoryMetricsResponse200EffectiveRangeType0,
        )
        from ..models.get_inventory_metrics_response_200_metrics_item import GetInventoryMetricsResponse200MetricsItem
        from ..models.get_inventory_metrics_response_200_object_metrics_item import (
            GetInventoryMetricsResponse200ObjectMetricsItem,
        )
        from ..models.get_inventory_metrics_response_200_pagination import GetInventoryMetricsResponse200Pagination
        from ..models.get_inventory_metrics_response_200_revisions import GetInventoryMetricsResponse200Revisions
        from ..models.get_inventory_metrics_response_200_staleness import GetInventoryMetricsResponse200Staleness
        from ..models.get_inventory_metrics_response_200_sync import GetInventoryMetricsResponse200Sync

        d = dict(src_dict)
        coverage = GetInventoryMetricsResponse200Coverage.from_dict(d.pop("coverage"))

        basis_note = d.pop("basis_note")

        account = GetInventoryMetricsResponse200Account.from_dict(d.pop("account"))

        sync = GetInventoryMetricsResponse200Sync.from_dict(d.pop("sync"))

        staleness = GetInventoryMetricsResponse200Staleness.from_dict(d.pop("staleness"))

        metrics = []
        _metrics = d.pop("metrics")
        for metrics_item_data in _metrics:
            metrics_item = GetInventoryMetricsResponse200MetricsItem.from_dict(metrics_item_data)

            metrics.append(metrics_item)

        changes = []
        _changes = d.pop("changes")
        for changes_item_data in _changes:
            changes_item = GetInventoryMetricsResponse200ChangesItem.from_dict(changes_item_data)

            changes.append(changes_item)

        activities = []
        _activities = d.pop("activities")
        for activities_item_data in _activities:
            activities_item = GetInventoryMetricsResponse200ActivitiesItem.from_dict(activities_item_data)

            activities.append(activities_item)

        def _parse_activity_history(data: object) -> GetInventoryMetricsResponse200ActivityHistoryType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                activity_history_type_0 = GetInventoryMetricsResponse200ActivityHistoryType0.from_dict(data)

                return activity_history_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetInventoryMetricsResponse200ActivityHistoryType0 | None, data)

        activity_history = _parse_activity_history(d.pop("activity_history"))

        def _parse_effective_range(data: object) -> GetInventoryMetricsResponse200EffectiveRangeType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                effective_range_type_0 = GetInventoryMetricsResponse200EffectiveRangeType0.from_dict(data)

                return effective_range_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetInventoryMetricsResponse200EffectiveRangeType0 | None, data)

        effective_range = _parse_effective_range(d.pop("effective_range"))

        object_metrics = []
        _object_metrics = d.pop("object_metrics")
        for object_metrics_item_data in _object_metrics:
            object_metrics_item = GetInventoryMetricsResponse200ObjectMetricsItem.from_dict(object_metrics_item_data)

            object_metrics.append(object_metrics_item)

        def _parse_unmatched_arrivals(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        unmatched_arrivals = _parse_unmatched_arrivals(d.pop("unmatched_arrivals"))

        _revisions = d.pop("revisions", UNSET)
        revisions: GetInventoryMetricsResponse200Revisions | Unset
        if isinstance(_revisions, Unset):
            revisions = UNSET
        else:
            revisions = GetInventoryMetricsResponse200Revisions.from_dict(_revisions)

        _pagination = d.pop("pagination", UNSET)
        pagination: GetInventoryMetricsResponse200Pagination | Unset
        if isinstance(_pagination, Unset):
            pagination = UNSET
        else:
            pagination = GetInventoryMetricsResponse200Pagination.from_dict(_pagination)

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor", UNSET))

        get_inventory_metrics_response_200 = cls(
            coverage=coverage,
            basis_note=basis_note,
            account=account,
            sync=sync,
            staleness=staleness,
            metrics=metrics,
            changes=changes,
            activities=activities,
            activity_history=activity_history,
            effective_range=effective_range,
            object_metrics=object_metrics,
            unmatched_arrivals=unmatched_arrivals,
            revisions=revisions,
            pagination=pagination,
            next_cursor=next_cursor,
        )

        get_inventory_metrics_response_200.additional_properties = d
        return get_inventory_metrics_response_200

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
