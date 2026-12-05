from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.list_workspaces_response_200_workspaces_item import ListWorkspacesResponse200WorkspacesItem


T = TypeVar("T", bound="ListWorkspacesResponse200")


@_attrs_define
class ListWorkspacesResponse200:
    """
    Attributes:
        workspaces (list[ListWorkspacesResponse200WorkspacesItem]):
        total (int): How many workspaces the key reaches in all.
        next_cursor (int | None): Send as cursor to read the next page. Null on the last page.
        truncated (bool): True when more workspaces follow this page.
    """

    workspaces: list[ListWorkspacesResponse200WorkspacesItem]
    total: int
    next_cursor: int | None
    truncated: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        workspaces = []
        for workspaces_item_data in self.workspaces:
            workspaces_item = workspaces_item_data.to_dict()
            workspaces.append(workspaces_item)

        total = self.total

        next_cursor: int | None
        next_cursor = self.next_cursor

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "workspaces": workspaces,
                "total": total,
                "next_cursor": next_cursor,
                "truncated": truncated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_workspaces_response_200_workspaces_item import ListWorkspacesResponse200WorkspacesItem

        d = dict(src_dict)
        workspaces = []
        _workspaces = d.pop("workspaces")
        for workspaces_item_data in _workspaces:
            workspaces_item = ListWorkspacesResponse200WorkspacesItem.from_dict(workspaces_item_data)

            workspaces.append(workspaces_item)

        total = d.pop("total")

        def _parse_next_cursor(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        truncated = d.pop("truncated")

        list_workspaces_response_200 = cls(
            workspaces=workspaces,
            total=total,
            next_cursor=next_cursor,
            truncated=truncated,
        )

        list_workspaces_response_200.additional_properties = d
        return list_workspaces_response_200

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
