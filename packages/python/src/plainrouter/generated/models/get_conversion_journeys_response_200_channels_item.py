from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_conversion_journeys_response_200_channels_item_claimed_value_type_0 import (
        GetConversionJourneysResponse200ChannelsItemClaimedValueType0,
    )
    from ..models.get_conversion_journeys_response_200_channels_item_earned_value_type_0 import (
        GetConversionJourneysResponse200ChannelsItemEarnedValueType0,
    )


T = TypeVar("T", bound="GetConversionJourneysResponse200ChannelsItem")


@_attrs_define
class GetConversionJourneysResponse200ChannelsItem:
    """
    Attributes:
        value (int | None | str):
        appeared_in (int):
        earned (str):
        earned_value (GetConversionJourneysResponse200ChannelsItemEarnedValueType0 | list[str]):
        basis_note (str):
        claimed_purchases (None | str):
        claimed_value (GetConversionJourneysResponse200ChannelsItemClaimedValueType0 | list[str] | None):
        claimed_unavailable_reason (None | str):
        meta_claim_account_ids (list[int]):
        meta_attribution_settings (list[str] | None):
        meta_attribution_unavailable_reason (None | str):
    """

    value: int | None | str
    appeared_in: int
    earned: str
    earned_value: GetConversionJourneysResponse200ChannelsItemEarnedValueType0 | list[str]
    basis_note: str
    claimed_purchases: None | str
    claimed_value: GetConversionJourneysResponse200ChannelsItemClaimedValueType0 | list[str] | None
    claimed_unavailable_reason: None | str
    meta_claim_account_ids: list[int]
    meta_attribution_settings: list[str] | None
    meta_attribution_unavailable_reason: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_conversion_journeys_response_200_channels_item_claimed_value_type_0 import (
            GetConversionJourneysResponse200ChannelsItemClaimedValueType0,
        )
        from ..models.get_conversion_journeys_response_200_channels_item_earned_value_type_0 import (
            GetConversionJourneysResponse200ChannelsItemEarnedValueType0,
        )

        value: int | None | str
        value = self.value

        appeared_in = self.appeared_in

        earned = self.earned

        earned_value: dict[str, Any] | list[str]
        if isinstance(self.earned_value, GetConversionJourneysResponse200ChannelsItemEarnedValueType0):
            earned_value = self.earned_value.to_dict()
        else:
            earned_value = self.earned_value

        basis_note = self.basis_note

        claimed_purchases: None | str
        claimed_purchases = self.claimed_purchases

        claimed_value: dict[str, Any] | list[str] | None
        if isinstance(self.claimed_value, GetConversionJourneysResponse200ChannelsItemClaimedValueType0):
            claimed_value = self.claimed_value.to_dict()
        elif isinstance(self.claimed_value, list):
            claimed_value = self.claimed_value

        else:
            claimed_value = self.claimed_value

        claimed_unavailable_reason: None | str
        claimed_unavailable_reason = self.claimed_unavailable_reason

        meta_claim_account_ids = self.meta_claim_account_ids

        meta_attribution_settings: list[str] | None
        if isinstance(self.meta_attribution_settings, list):
            meta_attribution_settings = self.meta_attribution_settings

        else:
            meta_attribution_settings = self.meta_attribution_settings

        meta_attribution_unavailable_reason: None | str
        meta_attribution_unavailable_reason = self.meta_attribution_unavailable_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "value": value,
                "appeared_in": appeared_in,
                "earned": earned,
                "earned_value": earned_value,
                "basis_note": basis_note,
                "claimed_purchases": claimed_purchases,
                "claimed_value": claimed_value,
                "claimed_unavailable_reason": claimed_unavailable_reason,
                "meta_claim_account_ids": meta_claim_account_ids,
                "meta_attribution_settings": meta_attribution_settings,
                "meta_attribution_unavailable_reason": meta_attribution_unavailable_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_conversion_journeys_response_200_channels_item_claimed_value_type_0 import (
            GetConversionJourneysResponse200ChannelsItemClaimedValueType0,
        )
        from ..models.get_conversion_journeys_response_200_channels_item_earned_value_type_0 import (
            GetConversionJourneysResponse200ChannelsItemEarnedValueType0,
        )

        d = dict(src_dict)

        def _parse_value(data: object) -> int | None | str:
            if data is None:
                return data
            return cast(int | None | str, data)

        value = _parse_value(d.pop("value"))

        appeared_in = d.pop("appeared_in")

        earned = d.pop("earned")

        def _parse_earned_value(
            data: object,
        ) -> GetConversionJourneysResponse200ChannelsItemEarnedValueType0 | list[str]:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                earned_value_type_0 = GetConversionJourneysResponse200ChannelsItemEarnedValueType0.from_dict(data)

                return earned_value_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            earned_value_type_1 = cast(list[str], data)

            return earned_value_type_1

        earned_value = _parse_earned_value(d.pop("earned_value"))

        basis_note = d.pop("basis_note")

        def _parse_claimed_purchases(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        claimed_purchases = _parse_claimed_purchases(d.pop("claimed_purchases"))

        def _parse_claimed_value(
            data: object,
        ) -> GetConversionJourneysResponse200ChannelsItemClaimedValueType0 | list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                claimed_value_type_0 = GetConversionJourneysResponse200ChannelsItemClaimedValueType0.from_dict(data)

                return claimed_value_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                claimed_value_type_1 = cast(list[str], data)

                return claimed_value_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetConversionJourneysResponse200ChannelsItemClaimedValueType0 | list[str] | None, data)

        claimed_value = _parse_claimed_value(d.pop("claimed_value"))

        def _parse_claimed_unavailable_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        claimed_unavailable_reason = _parse_claimed_unavailable_reason(d.pop("claimed_unavailable_reason"))

        meta_claim_account_ids = cast(list[int], d.pop("meta_claim_account_ids"))

        def _parse_meta_attribution_settings(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                meta_attribution_settings_type_0 = cast(list[str], data)

                return meta_attribution_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        meta_attribution_settings = _parse_meta_attribution_settings(d.pop("meta_attribution_settings"))

        def _parse_meta_attribution_unavailable_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_attribution_unavailable_reason = _parse_meta_attribution_unavailable_reason(
            d.pop("meta_attribution_unavailable_reason")
        )

        get_conversion_journeys_response_200_channels_item = cls(
            value=value,
            appeared_in=appeared_in,
            earned=earned,
            earned_value=earned_value,
            basis_note=basis_note,
            claimed_purchases=claimed_purchases,
            claimed_value=claimed_value,
            claimed_unavailable_reason=claimed_unavailable_reason,
            meta_claim_account_ids=meta_claim_account_ids,
            meta_attribution_settings=meta_attribution_settings,
            meta_attribution_unavailable_reason=meta_attribution_unavailable_reason,
        )

        get_conversion_journeys_response_200_channels_item.additional_properties = d
        return get_conversion_journeys_response_200_channels_item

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
