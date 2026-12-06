from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ActionPolicyReadDataAutoPermissions")


@_attrs_define
class ActionPolicyReadDataAutoPermissions:
    """
    Attributes:
        pause (bool):
        activate_ad (bool):
        activate_campaign_or_ad_set (bool):
        lower_budget (bool):
        raise_budget (bool):
        upload_image (bool):
        create_paused_ad (bool):
        create_or_duplicate_ad_set (bool):
        create_campaign (bool):
        create_automation (bool):
        edit_automation (bool):
        turn_on_automation (bool):
    """

    pause: bool
    activate_ad: bool
    activate_campaign_or_ad_set: bool
    lower_budget: bool
    raise_budget: bool
    upload_image: bool
    create_paused_ad: bool
    create_or_duplicate_ad_set: bool
    create_campaign: bool
    create_automation: bool
    edit_automation: bool
    turn_on_automation: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pause = self.pause

        activate_ad = self.activate_ad

        activate_campaign_or_ad_set = self.activate_campaign_or_ad_set

        lower_budget = self.lower_budget

        raise_budget = self.raise_budget

        upload_image = self.upload_image

        create_paused_ad = self.create_paused_ad

        create_or_duplicate_ad_set = self.create_or_duplicate_ad_set

        create_campaign = self.create_campaign

        create_automation = self.create_automation

        edit_automation = self.edit_automation

        turn_on_automation = self.turn_on_automation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pause": pause,
                "activate_ad": activate_ad,
                "activate_campaign_or_ad_set": activate_campaign_or_ad_set,
                "lower_budget": lower_budget,
                "raise_budget": raise_budget,
                "upload_image": upload_image,
                "create_paused_ad": create_paused_ad,
                "create_or_duplicate_ad_set": create_or_duplicate_ad_set,
                "create_campaign": create_campaign,
                "create_automation": create_automation,
                "edit_automation": edit_automation,
                "turn_on_automation": turn_on_automation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pause = d.pop("pause")

        activate_ad = d.pop("activate_ad")

        activate_campaign_or_ad_set = d.pop("activate_campaign_or_ad_set")

        lower_budget = d.pop("lower_budget")

        raise_budget = d.pop("raise_budget")

        upload_image = d.pop("upload_image")

        create_paused_ad = d.pop("create_paused_ad")

        create_or_duplicate_ad_set = d.pop("create_or_duplicate_ad_set")

        create_campaign = d.pop("create_campaign")

        create_automation = d.pop("create_automation")

        edit_automation = d.pop("edit_automation")

        turn_on_automation = d.pop("turn_on_automation")

        action_policy_read_data_auto_permissions = cls(
            pause=pause,
            activate_ad=activate_ad,
            activate_campaign_or_ad_set=activate_campaign_or_ad_set,
            lower_budget=lower_budget,
            raise_budget=raise_budget,
            upload_image=upload_image,
            create_paused_ad=create_paused_ad,
            create_or_duplicate_ad_set=create_or_duplicate_ad_set,
            create_campaign=create_campaign,
            create_automation=create_automation,
            edit_automation=edit_automation,
            turn_on_automation=turn_on_automation,
        )

        action_policy_read_data_auto_permissions.additional_properties = d
        return action_policy_read_data_auto_permissions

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
