from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0_activity_type_0 import (
        GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0,
    )
    from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0_revisable import (
        GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0Revisable,
    )
    from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0_unread_days import (
        GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UnreadDays,
    )
    from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0_untagged_spend import (
        GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UntaggedSpend,
    )


T = TypeVar("T", bound="GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0")


@_attrs_define
class GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0:
    """
    Attributes:
        account_id (int):
        other_account_ids (list[int]):
        note (str):
        revisable (GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0Revisable):
        unread_days (GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UnreadDays):
        activity (GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0 | None):
        untagged_spend (GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UntaggedSpend):
    """

    account_id: int
    other_account_ids: list[int]
    note: str
    revisable: GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0Revisable
    unread_days: GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UnreadDays
    activity: GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0 | None
    untagged_spend: GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UntaggedSpend
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0_activity_type_0 import (
            GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0,
        )

        account_id = self.account_id

        other_account_ids = self.other_account_ids

        note = self.note

        revisable = self.revisable.to_dict()

        unread_days = self.unread_days.to_dict()

        activity: dict[str, Any] | None
        if isinstance(self.activity, GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0):
            activity = self.activity.to_dict()
        else:
            activity = self.activity

        untagged_spend = self.untagged_spend.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_id": account_id,
                "other_account_ids": other_account_ids,
                "note": note,
                "revisable": revisable,
                "unread_days": unread_days,
                "activity": activity,
                "untagged_spend": untagged_spend,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0_activity_type_0 import (
            GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0,
        )
        from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0_revisable import (
            GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0Revisable,
        )
        from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0_unread_days import (
            GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UnreadDays,
        )
        from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0_untagged_spend import (
            GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UntaggedSpend,
        )

        d = dict(src_dict)
        account_id = d.pop("account_id")

        other_account_ids = cast(list[int], d.pop("other_account_ids"))

        note = d.pop("note")

        revisable = GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0Revisable.from_dict(
            d.pop("revisable")
        )

        unread_days = GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UnreadDays.from_dict(
            d.pop("unread_days")
        )

        def _parse_activity(
            data: object,
        ) -> GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                activity_type_0 = GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0.from_dict(
                    data
                )

                return activity_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0 | None, data)

        activity = _parse_activity(d.pop("activity"))

        untagged_spend = GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UntaggedSpend.from_dict(
            d.pop("untagged_spend")
        )

        get_monthly_statements_response_200_statements_item_coverage_meta_type_0 = cls(
            account_id=account_id,
            other_account_ids=other_account_ids,
            note=note,
            revisable=revisable,
            unread_days=unread_days,
            activity=activity,
            untagged_spend=untagged_spend,
        )

        get_monthly_statements_response_200_statements_item_coverage_meta_type_0.additional_properties = d
        return get_monthly_statements_response_200_statements_item_coverage_meta_type_0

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
