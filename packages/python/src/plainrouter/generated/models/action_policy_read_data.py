from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.action_policy_read_data_agent_mode import ActionPolicyReadDataAgentMode
from ..models.action_policy_read_data_execution_mode import ActionPolicyReadDataExecutionMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.action_policy_read_data_account_policy import ActionPolicyReadDataAccountPolicy
    from ..models.action_policy_read_data_auto_permissions import ActionPolicyReadDataAutoPermissions


T = TypeVar("T", bound="ActionPolicyReadData")


@_attrs_define
class ActionPolicyReadData:
    """
    Attributes:
        id (int | None):
        workspace_id (int):
        execution_mode (ActionPolicyReadDataExecutionMode):
        agent_mode (ActionPolicyReadDataAgentMode):
        auto_permissions (ActionPolicyReadDataAutoPermissions):
        outcome_check_after_hours (int):
        anomaly_threshold_percent (str):
        account_policy (ActionPolicyReadDataAccountPolicy | Unset): Present only for workspaces enabled for the daily-
            budget ceiling setting. Missing or null ceilings are off. This setting is not enforced yet.
    """

    id: int | None
    workspace_id: int
    execution_mode: ActionPolicyReadDataExecutionMode
    agent_mode: ActionPolicyReadDataAgentMode
    auto_permissions: ActionPolicyReadDataAutoPermissions
    outcome_check_after_hours: int
    anomaly_threshold_percent: str
    account_policy: ActionPolicyReadDataAccountPolicy | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None
        id = self.id

        workspace_id = self.workspace_id

        execution_mode = self.execution_mode.value

        agent_mode = self.agent_mode.value

        auto_permissions = self.auto_permissions.to_dict()

        outcome_check_after_hours = self.outcome_check_after_hours

        anomaly_threshold_percent = self.anomaly_threshold_percent

        account_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account_policy, Unset):
            account_policy = self.account_policy.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "workspace_id": workspace_id,
                "execution_mode": execution_mode,
                "agent_mode": agent_mode,
                "auto_permissions": auto_permissions,
                "outcome_check_after_hours": outcome_check_after_hours,
                "anomaly_threshold_percent": anomaly_threshold_percent,
            }
        )
        if account_policy is not UNSET:
            field_dict["account_policy"] = account_policy

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.action_policy_read_data_account_policy import ActionPolicyReadDataAccountPolicy
        from ..models.action_policy_read_data_auto_permissions import ActionPolicyReadDataAutoPermissions

        d = dict(src_dict)

        def _parse_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        id = _parse_id(d.pop("id"))

        workspace_id = d.pop("workspace_id")

        execution_mode = ActionPolicyReadDataExecutionMode(d.pop("execution_mode"))

        agent_mode = ActionPolicyReadDataAgentMode(d.pop("agent_mode"))

        auto_permissions = ActionPolicyReadDataAutoPermissions.from_dict(d.pop("auto_permissions"))

        outcome_check_after_hours = d.pop("outcome_check_after_hours")

        anomaly_threshold_percent = d.pop("anomaly_threshold_percent")

        _account_policy = d.pop("account_policy", UNSET)
        account_policy: ActionPolicyReadDataAccountPolicy | Unset
        if isinstance(_account_policy, Unset):
            account_policy = UNSET
        else:
            account_policy = ActionPolicyReadDataAccountPolicy.from_dict(_account_policy)

        action_policy_read_data = cls(
            id=id,
            workspace_id=workspace_id,
            execution_mode=execution_mode,
            agent_mode=agent_mode,
            auto_permissions=auto_permissions,
            outcome_check_after_hours=outcome_check_after_hours,
            anomaly_threshold_percent=anomaly_threshold_percent,
            account_policy=account_policy,
        )

        action_policy_read_data.additional_properties = d
        return action_policy_read_data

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
