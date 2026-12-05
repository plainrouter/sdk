from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ActionPolicyReadDataAccountPolicy")


@_attrs_define
class ActionPolicyReadDataAccountPolicy:
    """Present only for workspaces enabled for the daily-budget ceiling setting. Missing or null ceilings are off. This
    setting is not enforced yet.

        Attributes:
            daily_budget_ceiling_minor (None | str): Exact non-negative minor-unit amount encoded as a string to preserve
                integer precision. Null means off.
            currency (None | str): Currency of the stored policy, or the current account currency when no policy exists.
            revision (int):
            note (str): Lifetime budgets are excluded.
    """

    daily_budget_ceiling_minor: None | str
    currency: None | str
    revision: int
    note: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        daily_budget_ceiling_minor: None | str
        daily_budget_ceiling_minor = self.daily_budget_ceiling_minor

        currency: None | str
        currency = self.currency

        revision = self.revision

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "daily_budget_ceiling_minor": daily_budget_ceiling_minor,
                "currency": currency,
                "revision": revision,
                "note": note,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_daily_budget_ceiling_minor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        daily_budget_ceiling_minor = _parse_daily_budget_ceiling_minor(d.pop("daily_budget_ceiling_minor"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        revision = d.pop("revision")

        note = d.pop("note")

        action_policy_read_data_account_policy = cls(
            daily_budget_ceiling_minor=daily_budget_ceiling_minor,
            currency=currency,
            revision=revision,
            note=note,
        )

        action_policy_read_data_account_policy.additional_properties = d
        return action_policy_read_data_account_policy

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
