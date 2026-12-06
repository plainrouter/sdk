from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_cac_by_channel_response_200_channels_item_cac_type_0 import (
        GetCacByChannelResponse200ChannelsItemCacType0,
    )
    from ..models.get_cac_by_channel_response_200_channels_item_claimed_cost_per_result_type_0 import (
        GetCacByChannelResponse200ChannelsItemClaimedCostPerResultType0,
    )
    from ..models.get_cac_by_channel_response_200_channels_item_claimed_value_type_0 import (
        GetCacByChannelResponse200ChannelsItemClaimedValueType0,
    )
    from ..models.get_cac_by_channel_response_200_channels_item_earned_value_type_0 import (
        GetCacByChannelResponse200ChannelsItemEarnedValueType0,
    )
    from ..models.get_cac_by_channel_response_200_channels_item_spend_coverage import (
        GetCacByChannelResponse200ChannelsItemSpendCoverage,
    )
    from ..models.get_cac_by_channel_response_200_channels_item_spend_type_0_item import (
        GetCacByChannelResponse200ChannelsItemSpendType0Item,
    )


T = TypeVar("T", bound="GetCacByChannelResponse200ChannelsItem")


@_attrs_define
class GetCacByChannelResponse200ChannelsItem:
    """
    Attributes:
        value (int | None | str):
        appeared_in (int):
        earned (str):
        earned_value (GetCacByChannelResponse200ChannelsItemEarnedValueType0 | list[str]):
        basis_note (str):
        claimed_purchases (None | str):
        claimed_value (GetCacByChannelResponse200ChannelsItemClaimedValueType0 | list[str] | None):
        claimed_unavailable_reason (None | str):
        meta_claim_account_ids (list[int]):
        meta_attribution_settings (list[str] | None):
        meta_attribution_unavailable_reason (None | str):
        spend (list[GetCacByChannelResponse200ChannelsItemSpendType0Item] | None):
        spend_unavailable_reason (None | str):
        spend_coverage (GetCacByChannelResponse200ChannelsItemSpendCoverage):
        cac (GetCacByChannelResponse200ChannelsItemCacType0 | None):
        cac_unavailable_reason (None | str):
        spend_cac_unavailable_reason (str | Unset):
        claimed_cost_per_result (GetCacByChannelResponse200ChannelsItemClaimedCostPerResultType0 | None | str | Unset):
        claimed_cost_unavailable_reason (None | str | Unset):
        claimed_cost_label (str | Unset):
    """

    value: int | None | str
    appeared_in: int
    earned: str
    earned_value: GetCacByChannelResponse200ChannelsItemEarnedValueType0 | list[str]
    basis_note: str
    claimed_purchases: None | str
    claimed_value: GetCacByChannelResponse200ChannelsItemClaimedValueType0 | list[str] | None
    claimed_unavailable_reason: None | str
    meta_claim_account_ids: list[int]
    meta_attribution_settings: list[str] | None
    meta_attribution_unavailable_reason: None | str
    spend: list[GetCacByChannelResponse200ChannelsItemSpendType0Item] | None
    spend_unavailable_reason: None | str
    spend_coverage: GetCacByChannelResponse200ChannelsItemSpendCoverage
    cac: GetCacByChannelResponse200ChannelsItemCacType0 | None
    cac_unavailable_reason: None | str
    spend_cac_unavailable_reason: str | Unset = UNSET
    claimed_cost_per_result: GetCacByChannelResponse200ChannelsItemClaimedCostPerResultType0 | None | str | Unset = (
        UNSET
    )
    claimed_cost_unavailable_reason: None | str | Unset = UNSET
    claimed_cost_label: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_cac_by_channel_response_200_channels_item_cac_type_0 import (
            GetCacByChannelResponse200ChannelsItemCacType0,
        )
        from ..models.get_cac_by_channel_response_200_channels_item_claimed_cost_per_result_type_0 import (
            GetCacByChannelResponse200ChannelsItemClaimedCostPerResultType0,
        )
        from ..models.get_cac_by_channel_response_200_channels_item_claimed_value_type_0 import (
            GetCacByChannelResponse200ChannelsItemClaimedValueType0,
        )
        from ..models.get_cac_by_channel_response_200_channels_item_earned_value_type_0 import (
            GetCacByChannelResponse200ChannelsItemEarnedValueType0,
        )

        value: int | None | str
        value = self.value

        appeared_in = self.appeared_in

        earned = self.earned

        earned_value: dict[str, Any] | list[str]
        if isinstance(self.earned_value, GetCacByChannelResponse200ChannelsItemEarnedValueType0):
            earned_value = self.earned_value.to_dict()
        else:
            earned_value = self.earned_value

        basis_note = self.basis_note

        claimed_purchases: None | str
        claimed_purchases = self.claimed_purchases

        claimed_value: dict[str, Any] | list[str] | None
        if isinstance(self.claimed_value, GetCacByChannelResponse200ChannelsItemClaimedValueType0):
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

        spend: list[dict[str, Any]] | None
        if isinstance(self.spend, list):
            spend = []
            for spend_type_0_item_data in self.spend:
                spend_type_0_item = spend_type_0_item_data.to_dict()
                spend.append(spend_type_0_item)

        else:
            spend = self.spend

        spend_unavailable_reason: None | str
        spend_unavailable_reason = self.spend_unavailable_reason

        spend_coverage = self.spend_coverage.to_dict()

        cac: dict[str, Any] | None
        if isinstance(self.cac, GetCacByChannelResponse200ChannelsItemCacType0):
            cac = self.cac.to_dict()
        else:
            cac = self.cac

        cac_unavailable_reason: None | str
        cac_unavailable_reason = self.cac_unavailable_reason

        spend_cac_unavailable_reason = self.spend_cac_unavailable_reason

        claimed_cost_per_result: dict[str, Any] | None | str | Unset
        if isinstance(self.claimed_cost_per_result, Unset):
            claimed_cost_per_result = UNSET
        elif isinstance(self.claimed_cost_per_result, GetCacByChannelResponse200ChannelsItemClaimedCostPerResultType0):
            claimed_cost_per_result = self.claimed_cost_per_result.to_dict()
        else:
            claimed_cost_per_result = self.claimed_cost_per_result

        claimed_cost_unavailable_reason: None | str | Unset
        if isinstance(self.claimed_cost_unavailable_reason, Unset):
            claimed_cost_unavailable_reason = UNSET
        else:
            claimed_cost_unavailable_reason = self.claimed_cost_unavailable_reason

        claimed_cost_label = self.claimed_cost_label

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
                "spend": spend,
                "spend_unavailable_reason": spend_unavailable_reason,
                "spend_coverage": spend_coverage,
                "cac": cac,
                "cac_unavailable_reason": cac_unavailable_reason,
            }
        )
        if spend_cac_unavailable_reason is not UNSET:
            field_dict["spend_cac_unavailable_reason"] = spend_cac_unavailable_reason
        if claimed_cost_per_result is not UNSET:
            field_dict["claimed_cost_per_result"] = claimed_cost_per_result
        if claimed_cost_unavailable_reason is not UNSET:
            field_dict["claimed_cost_unavailable_reason"] = claimed_cost_unavailable_reason
        if claimed_cost_label is not UNSET:
            field_dict["claimed_cost_label"] = claimed_cost_label

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_cac_by_channel_response_200_channels_item_cac_type_0 import (
            GetCacByChannelResponse200ChannelsItemCacType0,
        )
        from ..models.get_cac_by_channel_response_200_channels_item_claimed_cost_per_result_type_0 import (
            GetCacByChannelResponse200ChannelsItemClaimedCostPerResultType0,
        )
        from ..models.get_cac_by_channel_response_200_channels_item_claimed_value_type_0 import (
            GetCacByChannelResponse200ChannelsItemClaimedValueType0,
        )
        from ..models.get_cac_by_channel_response_200_channels_item_earned_value_type_0 import (
            GetCacByChannelResponse200ChannelsItemEarnedValueType0,
        )
        from ..models.get_cac_by_channel_response_200_channels_item_spend_coverage import (
            GetCacByChannelResponse200ChannelsItemSpendCoverage,
        )
        from ..models.get_cac_by_channel_response_200_channels_item_spend_type_0_item import (
            GetCacByChannelResponse200ChannelsItemSpendType0Item,
        )

        d = dict(src_dict)

        def _parse_value(data: object) -> int | None | str:
            if data is None:
                return data
            return cast(int | None | str, data)

        value = _parse_value(d.pop("value"))

        appeared_in = d.pop("appeared_in")

        earned = d.pop("earned")

        def _parse_earned_value(data: object) -> GetCacByChannelResponse200ChannelsItemEarnedValueType0 | list[str]:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                earned_value_type_0 = GetCacByChannelResponse200ChannelsItemEarnedValueType0.from_dict(data)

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
        ) -> GetCacByChannelResponse200ChannelsItemClaimedValueType0 | list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                claimed_value_type_0 = GetCacByChannelResponse200ChannelsItemClaimedValueType0.from_dict(data)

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
            return cast(GetCacByChannelResponse200ChannelsItemClaimedValueType0 | list[str] | None, data)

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

        def _parse_spend(data: object) -> list[GetCacByChannelResponse200ChannelsItemSpendType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                spend_type_0 = []
                _spend_type_0 = data
                for spend_type_0_item_data in _spend_type_0:
                    spend_type_0_item = GetCacByChannelResponse200ChannelsItemSpendType0Item.from_dict(
                        spend_type_0_item_data
                    )

                    spend_type_0.append(spend_type_0_item)

                return spend_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GetCacByChannelResponse200ChannelsItemSpendType0Item] | None, data)

        spend = _parse_spend(d.pop("spend"))

        def _parse_spend_unavailable_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        spend_unavailable_reason = _parse_spend_unavailable_reason(d.pop("spend_unavailable_reason"))

        spend_coverage = GetCacByChannelResponse200ChannelsItemSpendCoverage.from_dict(d.pop("spend_coverage"))

        def _parse_cac(data: object) -> GetCacByChannelResponse200ChannelsItemCacType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cac_type_0 = GetCacByChannelResponse200ChannelsItemCacType0.from_dict(data)

                return cac_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCacByChannelResponse200ChannelsItemCacType0 | None, data)

        cac = _parse_cac(d.pop("cac"))

        def _parse_cac_unavailable_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cac_unavailable_reason = _parse_cac_unavailable_reason(d.pop("cac_unavailable_reason"))

        spend_cac_unavailable_reason = d.pop("spend_cac_unavailable_reason", UNSET)

        def _parse_claimed_cost_per_result(
            data: object,
        ) -> GetCacByChannelResponse200ChannelsItemClaimedCostPerResultType0 | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                claimed_cost_per_result_type_0 = (
                    GetCacByChannelResponse200ChannelsItemClaimedCostPerResultType0.from_dict(data)
                )

                return claimed_cost_per_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCacByChannelResponse200ChannelsItemClaimedCostPerResultType0 | None | str | Unset, data)

        claimed_cost_per_result = _parse_claimed_cost_per_result(d.pop("claimed_cost_per_result", UNSET))

        def _parse_claimed_cost_unavailable_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        claimed_cost_unavailable_reason = _parse_claimed_cost_unavailable_reason(
            d.pop("claimed_cost_unavailable_reason", UNSET)
        )

        claimed_cost_label = d.pop("claimed_cost_label", UNSET)

        get_cac_by_channel_response_200_channels_item = cls(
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
            spend=spend,
            spend_unavailable_reason=spend_unavailable_reason,
            spend_coverage=spend_coverage,
            cac=cac,
            cac_unavailable_reason=cac_unavailable_reason,
            spend_cac_unavailable_reason=spend_cac_unavailable_reason,
            claimed_cost_per_result=claimed_cost_per_result,
            claimed_cost_unavailable_reason=claimed_cost_unavailable_reason,
            claimed_cost_label=claimed_cost_label,
        )

        get_cac_by_channel_response_200_channels_item.additional_properties = d
        return get_cac_by_channel_response_200_channels_item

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
