from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_monthly_statements_response_200_statements_item import (
        GetMonthlyStatementsResponse200StatementsItem,
    )


T = TypeVar("T", bound="GetMonthlyStatementsResponse200")


@_attrs_define
class GetMonthlyStatementsResponse200:
    """
    Attributes:
        basis_note (str): Explains the different counting bases; returned verbatim from the MCP read.
        note (str):
        statements (list[GetMonthlyStatementsResponse200StatementsItem]):
        has_more (bool):
    """

    basis_note: str
    note: str
    statements: list[GetMonthlyStatementsResponse200StatementsItem]
    has_more: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        basis_note = self.basis_note

        note = self.note

        statements = []
        for statements_item_data in self.statements:
            statements_item = statements_item_data.to_dict()
            statements.append(statements_item)

        has_more = self.has_more

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "basis_note": basis_note,
                "note": note,
                "statements": statements,
                "has_more": has_more,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_monthly_statements_response_200_statements_item import (
            GetMonthlyStatementsResponse200StatementsItem,
        )

        d = dict(src_dict)
        basis_note = d.pop("basis_note")

        note = d.pop("note")

        statements = []
        _statements = d.pop("statements")
        for statements_item_data in _statements:
            statements_item = GetMonthlyStatementsResponse200StatementsItem.from_dict(statements_item_data)

            statements.append(statements_item)

        has_more = d.pop("has_more")

        get_monthly_statements_response_200 = cls(
            basis_note=basis_note,
            note=note,
            statements=statements,
            has_more=has_more,
        )

        get_monthly_statements_response_200.additional_properties = d
        return get_monthly_statements_response_200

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
