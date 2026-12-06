from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_workspaces_response_200_workspaces_item_tier_type_1 import (
    ListWorkspacesResponse200WorkspacesItemTierType1,
)
from ..models.list_workspaces_response_200_workspaces_item_tier_type_2_type_1 import (
    ListWorkspacesResponse200WorkspacesItemTierType2Type1,
)
from ..models.list_workspaces_response_200_workspaces_item_tier_type_3_type_1 import (
    ListWorkspacesResponse200WorkspacesItemTierType3Type1,
)

T = TypeVar("T", bound="ListWorkspacesResponse200WorkspacesItem")


@_attrs_define
class ListWorkspacesResponse200WorkspacesItem:
    """
    Attributes:
        workspace_id (int):
        workspace_name (str):
        ad_account_name (None | str): The ad account the key is bound to, or the workspace's only active ad account.
            Null when there is none, or several and the key is not bound.
        tier (ListWorkspacesResponse200WorkspacesItemTierType1 | ListWorkspacesResponse200WorkspacesItemTierType2Type1 |
            ListWorkspacesResponse200WorkspacesItemTierType3Type1 | None): The key's tier in this workspace.
    """

    workspace_id: int
    workspace_name: str
    ad_account_name: None | str
    tier: (
        ListWorkspacesResponse200WorkspacesItemTierType1
        | ListWorkspacesResponse200WorkspacesItemTierType2Type1
        | ListWorkspacesResponse200WorkspacesItemTierType3Type1
        | None
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        workspace_name = self.workspace_name

        ad_account_name: None | str
        ad_account_name = self.ad_account_name

        tier: None | str
        if isinstance(self.tier, ListWorkspacesResponse200WorkspacesItemTierType1):
            tier = self.tier.value
        elif isinstance(self.tier, ListWorkspacesResponse200WorkspacesItemTierType2Type1):
            tier = self.tier.value
        elif isinstance(self.tier, ListWorkspacesResponse200WorkspacesItemTierType3Type1):
            tier = self.tier.value
        else:
            tier = self.tier

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "workspace_id": workspace_id,
                "workspace_name": workspace_name,
                "ad_account_name": ad_account_name,
                "tier": tier,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        workspace_id = d.pop("workspace_id")

        workspace_name = d.pop("workspace_name")

        def _parse_ad_account_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ad_account_name = _parse_ad_account_name(d.pop("ad_account_name"))

        def _parse_tier(
            data: object,
        ) -> (
            ListWorkspacesResponse200WorkspacesItemTierType1
            | ListWorkspacesResponse200WorkspacesItemTierType2Type1
            | ListWorkspacesResponse200WorkspacesItemTierType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tier_type_1 = ListWorkspacesResponse200WorkspacesItemTierType1(data)

                return tier_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tier_type_2_type_1 = ListWorkspacesResponse200WorkspacesItemTierType2Type1(data)

                return tier_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tier_type_3_type_1 = ListWorkspacesResponse200WorkspacesItemTierType3Type1(data)

                return tier_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ListWorkspacesResponse200WorkspacesItemTierType1
                | ListWorkspacesResponse200WorkspacesItemTierType2Type1
                | ListWorkspacesResponse200WorkspacesItemTierType3Type1
                | None,
                data,
            )

        tier = _parse_tier(d.pop("tier"))

        list_workspaces_response_200_workspaces_item = cls(
            workspace_id=workspace_id,
            workspace_name=workspace_name,
            ad_account_name=ad_account_name,
            tier=tier,
        )

        list_workspaces_response_200_workspaces_item.additional_properties = d
        return list_workspaces_response_200_workspaces_item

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
