from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetMonthlyStatementsResponse200StatementsItemMetaType0ChangesBySourceItem")


@_attrs_define
class GetMonthlyStatementsResponse200StatementsItemMetaType0ChangesBySourceItem:
    """
    Attributes:
        source (str):
        changes (int):
    """

    source: str
    changes: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        changes = self.changes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
                "changes": changes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source = d.pop("source")

        changes = d.pop("changes")

        get_monthly_statements_response_200_statements_item_meta_type_0_changes_by_source_item = cls(
            source=source,
            changes=changes,
        )

        get_monthly_statements_response_200_statements_item_meta_type_0_changes_by_source_item.additional_properties = d
        return get_monthly_statements_response_200_statements_item_meta_type_0_changes_by_source_item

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
