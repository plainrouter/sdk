from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_account_inventory_response_200_objects_item_tag_reason_type_1 import (
    GetAccountInventoryResponse200ObjectsItemTagReasonType1,
)
from ..models.get_account_inventory_response_200_objects_item_tag_reason_type_2_type_1 import (
    GetAccountInventoryResponse200ObjectsItemTagReasonType2Type1,
)
from ..models.get_account_inventory_response_200_objects_item_tag_reason_type_3_type_1 import (
    GetAccountInventoryResponse200ObjectsItemTagReasonType3Type1,
)
from ..models.get_account_inventory_response_200_objects_item_tag_state_type_1 import (
    GetAccountInventoryResponse200ObjectsItemTagStateType1,
)
from ..models.get_account_inventory_response_200_objects_item_tag_state_type_2_type_1 import (
    GetAccountInventoryResponse200ObjectsItemTagStateType2Type1,
)
from ..models.get_account_inventory_response_200_objects_item_tag_state_type_3_type_1 import (
    GetAccountInventoryResponse200ObjectsItemTagStateType3Type1,
)

T = TypeVar("T", bound="GetAccountInventoryResponse200ObjectsItem")


@_attrs_define
class GetAccountInventoryResponse200ObjectsItem:
    """
    Attributes:
        tag_state (GetAccountInventoryResponse200ObjectsItemTagStateType1 |
            GetAccountInventoryResponse200ObjectsItemTagStateType2Type1 |
            GetAccountInventoryResponse200ObjectsItemTagStateType3Type1 | None):
        tag_reason (GetAccountInventoryResponse200ObjectsItemTagReasonType1 |
            GetAccountInventoryResponse200ObjectsItemTagReasonType2Type1 |
            GetAccountInventoryResponse200ObjectsItemTagReasonType3Type1 | None):
    """

    tag_state: (
        GetAccountInventoryResponse200ObjectsItemTagStateType1
        | GetAccountInventoryResponse200ObjectsItemTagStateType2Type1
        | GetAccountInventoryResponse200ObjectsItemTagStateType3Type1
        | None
    )
    tag_reason: (
        GetAccountInventoryResponse200ObjectsItemTagReasonType1
        | GetAccountInventoryResponse200ObjectsItemTagReasonType2Type1
        | GetAccountInventoryResponse200ObjectsItemTagReasonType3Type1
        | None
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tag_state: None | str
        if isinstance(self.tag_state, GetAccountInventoryResponse200ObjectsItemTagStateType1):
            tag_state = self.tag_state.value
        elif isinstance(self.tag_state, GetAccountInventoryResponse200ObjectsItemTagStateType2Type1):
            tag_state = self.tag_state.value
        elif isinstance(self.tag_state, GetAccountInventoryResponse200ObjectsItemTagStateType3Type1):
            tag_state = self.tag_state.value
        else:
            tag_state = self.tag_state

        tag_reason: None | str
        if isinstance(self.tag_reason, GetAccountInventoryResponse200ObjectsItemTagReasonType1):
            tag_reason = self.tag_reason.value
        elif isinstance(self.tag_reason, GetAccountInventoryResponse200ObjectsItemTagReasonType2Type1):
            tag_reason = self.tag_reason.value
        elif isinstance(self.tag_reason, GetAccountInventoryResponse200ObjectsItemTagReasonType3Type1):
            tag_reason = self.tag_reason.value
        else:
            tag_reason = self.tag_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tag_state": tag_state,
                "tag_reason": tag_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_tag_state(
            data: object,
        ) -> (
            GetAccountInventoryResponse200ObjectsItemTagStateType1
            | GetAccountInventoryResponse200ObjectsItemTagStateType2Type1
            | GetAccountInventoryResponse200ObjectsItemTagStateType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tag_state_type_1 = GetAccountInventoryResponse200ObjectsItemTagStateType1(data)

                return tag_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tag_state_type_2_type_1 = GetAccountInventoryResponse200ObjectsItemTagStateType2Type1(data)

                return tag_state_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tag_state_type_3_type_1 = GetAccountInventoryResponse200ObjectsItemTagStateType3Type1(data)

                return tag_state_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetAccountInventoryResponse200ObjectsItemTagStateType1
                | GetAccountInventoryResponse200ObjectsItemTagStateType2Type1
                | GetAccountInventoryResponse200ObjectsItemTagStateType3Type1
                | None,
                data,
            )

        tag_state = _parse_tag_state(d.pop("tag_state"))

        def _parse_tag_reason(
            data: object,
        ) -> (
            GetAccountInventoryResponse200ObjectsItemTagReasonType1
            | GetAccountInventoryResponse200ObjectsItemTagReasonType2Type1
            | GetAccountInventoryResponse200ObjectsItemTagReasonType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tag_reason_type_1 = GetAccountInventoryResponse200ObjectsItemTagReasonType1(data)

                return tag_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tag_reason_type_2_type_1 = GetAccountInventoryResponse200ObjectsItemTagReasonType2Type1(data)

                return tag_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tag_reason_type_3_type_1 = GetAccountInventoryResponse200ObjectsItemTagReasonType3Type1(data)

                return tag_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetAccountInventoryResponse200ObjectsItemTagReasonType1
                | GetAccountInventoryResponse200ObjectsItemTagReasonType2Type1
                | GetAccountInventoryResponse200ObjectsItemTagReasonType3Type1
                | None,
                data,
            )

        tag_reason = _parse_tag_reason(d.pop("tag_reason"))

        get_account_inventory_response_200_objects_item = cls(
            tag_state=tag_state,
            tag_reason=tag_reason,
        )

        get_account_inventory_response_200_objects_item.additional_properties = d
        return get_account_inventory_response_200_objects_item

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
