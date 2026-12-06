from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.action_copy_result import ActionCopyResult


T = TypeVar("T", bound="ActionDecisionReceiptReadDocument")


@_attrs_define
class ActionDecisionReceiptReadDocument:
    """
    Attributes:
        copy_result (ActionCopyResult | None | Unset):
    """

    copy_result: ActionCopyResult | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.action_copy_result import ActionCopyResult

        copy_result: dict[str, Any] | None | Unset
        if isinstance(self.copy_result, Unset):
            copy_result = UNSET
        elif isinstance(self.copy_result, ActionCopyResult):
            copy_result = self.copy_result.to_dict()
        else:
            copy_result = self.copy_result

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if copy_result is not UNSET:
            field_dict["copy_result"] = copy_result

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.action_copy_result import ActionCopyResult

        d = dict(src_dict)

        def _parse_copy_result(data: object) -> ActionCopyResult | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                copy_result_type_0 = ActionCopyResult.from_dict(data)

                return copy_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActionCopyResult | None | Unset, data)

        copy_result = _parse_copy_result(d.pop("copy_result", UNSET))

        action_decision_receipt_read_document = cls(
            copy_result=copy_result,
        )

        action_decision_receipt_read_document.additional_properties = d
        return action_decision_receipt_read_document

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
