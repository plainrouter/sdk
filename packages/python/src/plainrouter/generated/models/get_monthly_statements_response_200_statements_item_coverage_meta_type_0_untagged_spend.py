from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0_untagged_spend_window import (
        GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UntaggedSpendWindow,
    )


T = TypeVar("T", bound="GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UntaggedSpend")


@_attrs_define
class GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UntaggedSpend:
    """
    Attributes:
        basis_points (int | None):
        reason (None | str):
        window (GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UntaggedSpendWindow):
        note (str):
    """

    basis_points: int | None
    reason: None | str
    window: GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UntaggedSpendWindow
    note: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        basis_points: int | None
        basis_points = self.basis_points

        reason: None | str
        reason = self.reason

        window = self.window.to_dict()

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "basis_points": basis_points,
                "reason": reason,
                "window": window,
                "note": note,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0_untagged_spend_window import (
            GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UntaggedSpendWindow,
        )

        d = dict(src_dict)

        def _parse_basis_points(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        basis_points = _parse_basis_points(d.pop("basis_points"))

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        window = GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0UntaggedSpendWindow.from_dict(
            d.pop("window")
        )

        note = d.pop("note")

        get_monthly_statements_response_200_statements_item_coverage_meta_type_0_untagged_spend = cls(
            basis_points=basis_points,
            reason=reason,
            window=window,
            note=note,
        )

        get_monthly_statements_response_200_statements_item_coverage_meta_type_0_untagged_spend.additional_properties = d
        return get_monthly_statements_response_200_statements_item_coverage_meta_type_0_untagged_spend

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
