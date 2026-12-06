from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetCacByChannelResponse200ChannelsItemSpendType0Item")


@_attrs_define
class GetCacByChannelResponse200ChannelsItemSpendType0Item:
    """
    Attributes:
        currency (str):
        amount (str):
        source_table (str):
        latest_spend_date (None | str):
        platform_ad_account_ids (list[int]):
        cac (None | str):
        cac_unavailable_reason (None | str):
        claimed_cost_per_result (None | str | Unset):
        claimed_cost_unavailable_reason (None | str | Unset):
        claimed_cost_label (str | Unset):
        basis_note (str | Unset):
    """

    currency: str
    amount: str
    source_table: str
    latest_spend_date: None | str
    platform_ad_account_ids: list[int]
    cac: None | str
    cac_unavailable_reason: None | str
    claimed_cost_per_result: None | str | Unset = UNSET
    claimed_cost_unavailable_reason: None | str | Unset = UNSET
    claimed_cost_label: str | Unset = UNSET
    basis_note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        amount = self.amount

        source_table = self.source_table

        latest_spend_date: None | str
        latest_spend_date = self.latest_spend_date

        platform_ad_account_ids = self.platform_ad_account_ids

        cac: None | str
        cac = self.cac

        cac_unavailable_reason: None | str
        cac_unavailable_reason = self.cac_unavailable_reason

        claimed_cost_per_result: None | str | Unset
        if isinstance(self.claimed_cost_per_result, Unset):
            claimed_cost_per_result = UNSET
        else:
            claimed_cost_per_result = self.claimed_cost_per_result

        claimed_cost_unavailable_reason: None | str | Unset
        if isinstance(self.claimed_cost_unavailable_reason, Unset):
            claimed_cost_unavailable_reason = UNSET
        else:
            claimed_cost_unavailable_reason = self.claimed_cost_unavailable_reason

        claimed_cost_label = self.claimed_cost_label

        basis_note = self.basis_note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "currency": currency,
                "amount": amount,
                "source_table": source_table,
                "latest_spend_date": latest_spend_date,
                "platform_ad_account_ids": platform_ad_account_ids,
                "cac": cac,
                "cac_unavailable_reason": cac_unavailable_reason,
            }
        )
        if claimed_cost_per_result is not UNSET:
            field_dict["claimed_cost_per_result"] = claimed_cost_per_result
        if claimed_cost_unavailable_reason is not UNSET:
            field_dict["claimed_cost_unavailable_reason"] = claimed_cost_unavailable_reason
        if claimed_cost_label is not UNSET:
            field_dict["claimed_cost_label"] = claimed_cost_label
        if basis_note is not UNSET:
            field_dict["basis_note"] = basis_note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        currency = d.pop("currency")

        amount = d.pop("amount")

        source_table = d.pop("source_table")

        def _parse_latest_spend_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        latest_spend_date = _parse_latest_spend_date(d.pop("latest_spend_date"))

        platform_ad_account_ids = cast(list[int], d.pop("platform_ad_account_ids"))

        def _parse_cac(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cac = _parse_cac(d.pop("cac"))

        def _parse_cac_unavailable_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cac_unavailable_reason = _parse_cac_unavailable_reason(d.pop("cac_unavailable_reason"))

        def _parse_claimed_cost_per_result(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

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

        basis_note = d.pop("basis_note", UNSET)

        get_cac_by_channel_response_200_channels_item_spend_type_0_item = cls(
            currency=currency,
            amount=amount,
            source_table=source_table,
            latest_spend_date=latest_spend_date,
            platform_ad_account_ids=platform_ad_account_ids,
            cac=cac,
            cac_unavailable_reason=cac_unavailable_reason,
            claimed_cost_per_result=claimed_cost_per_result,
            claimed_cost_unavailable_reason=claimed_cost_unavailable_reason,
            claimed_cost_label=claimed_cost_label,
            basis_note=basis_note,
        )

        get_cac_by_channel_response_200_channels_item_spend_type_0_item.additional_properties = d
        return get_cac_by_channel_response_200_channels_item_spend_type_0_item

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
