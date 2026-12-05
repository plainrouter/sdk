from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.action_copy_result_reconciliation_type_0_method import ActionCopyResultReconciliationType0Method

T = TypeVar("T", bound="ActionCopyResultReconciliationType0")


@_attrs_define
class ActionCopyResultReconciliationType0:
    """
    Attributes:
        method (ActionCopyResultReconciliationType0Method):
        attempted_at (datetime.datetime | None):
        created_from (datetime.datetime | None):
        created_to (datetime.datetime | None):
        candidate_count (int | None):
        listing_complete (bool | None):
    """

    method: ActionCopyResultReconciliationType0Method
    attempted_at: datetime.datetime | None
    created_from: datetime.datetime | None
    created_to: datetime.datetime | None
    candidate_count: int | None
    listing_complete: bool | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method = self.method.value

        attempted_at: None | str
        if isinstance(self.attempted_at, datetime.datetime):
            attempted_at = self.attempted_at.isoformat()
        else:
            attempted_at = self.attempted_at

        created_from: None | str
        if isinstance(self.created_from, datetime.datetime):
            created_from = self.created_from.isoformat()
        else:
            created_from = self.created_from

        created_to: None | str
        if isinstance(self.created_to, datetime.datetime):
            created_to = self.created_to.isoformat()
        else:
            created_to = self.created_to

        candidate_count: int | None
        candidate_count = self.candidate_count

        listing_complete: bool | None
        listing_complete = self.listing_complete

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "method": method,
                "attempted_at": attempted_at,
                "created_from": created_from,
                "created_to": created_to,
                "candidate_count": candidate_count,
                "listing_complete": listing_complete,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        method = ActionCopyResultReconciliationType0Method(d.pop("method"))

        def _parse_attempted_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                attempted_at_type_0 = datetime.datetime.fromisoformat(data)

                return attempted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        attempted_at = _parse_attempted_at(d.pop("attempted_at"))

        def _parse_created_from(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_from_type_0 = datetime.datetime.fromisoformat(data)

                return created_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_from = _parse_created_from(d.pop("created_from"))

        def _parse_created_to(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_to_type_0 = datetime.datetime.fromisoformat(data)

                return created_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_to = _parse_created_to(d.pop("created_to"))

        def _parse_candidate_count(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        candidate_count = _parse_candidate_count(d.pop("candidate_count"))

        def _parse_listing_complete(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        listing_complete = _parse_listing_complete(d.pop("listing_complete"))

        action_copy_result_reconciliation_type_0 = cls(
            method=method,
            attempted_at=attempted_at,
            created_from=created_from,
            created_to=created_to,
            candidate_count=candidate_count,
            listing_complete=listing_complete,
        )

        action_copy_result_reconciliation_type_0.additional_properties = d
        return action_copy_result_reconciliation_type_0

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
