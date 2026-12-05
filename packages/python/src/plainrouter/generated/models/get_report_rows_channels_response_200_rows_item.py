from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetReportRowsChannelsResponse200RowsItem")


@_attrs_define
class GetReportRowsChannelsResponse200RowsItem:
    """
    Attributes:
        level (str): Dimension.
        channel (None | str): Dimension.
        currency (None | str): Dimension.
        from_ (str): Dimension.
        to (str): Dimension.
        model (str): Dimension.
        lookback_days (int): Dimension.
        conversion_kind (str): Dimension.
        counted_appeared_in (int): Counted by Plainrouter. Null stays null; it is never zero.
        counted_earned (str): Counted by Plainrouter. Null stays null; it is never zero.
        counted_earned_value (None | str): Counted by Plainrouter. Null stays null; it is never zero.
        platform_spend (None | str): As the ad platform named by platform_spend_source reports it.
        platform_spend_null_reason (None | str): Why the field it names is null, where the read gives a reason.
        platform_spend_source (None | str): The ad platform that reported platform_spend: meta or google_ads.
        platform_spend_latest_date (None | str): As the ad platform named by platform_spend_source reports it.
        platform_spend_complete (bool | None): As the ad platform named by platform_spend_source reports it.
        meta_claimed_purchases (None | str): As Meta reports it. Null stays null; it is never zero.
        meta_claimed_purchases_null_reason (None | str): Why the field it names is null, where the read gives a reason.
        meta_claimed_value (None | str): As Meta reports it. Null stays null; it is never zero.
        meta_claimed_cost_per_result (None | str): As Meta reports it. Null stays null; it is never zero.
        meta_claimed_cost_per_result_null_reason (None | str): Why the field it names is null, where the read gives a
            reason.
        meta_attribution_settings (None | str): As Meta reports it. Null stays null; it is never zero.
        meta_attribution_settings_null_reason (None | str): Why the field it names is null, where the read gives a
            reason.
        basis_note (str): How the two counting bases differ, verbatim from the JSON read.
        data_caveat (str): What to keep in mind when charting this row, in plain sentences.
    """

    level: str
    channel: None | str
    currency: None | str
    from_: str
    to: str
    model: str
    lookback_days: int
    conversion_kind: str
    counted_appeared_in: int
    counted_earned: str
    counted_earned_value: None | str
    platform_spend: None | str
    platform_spend_null_reason: None | str
    platform_spend_source: None | str
    platform_spend_latest_date: None | str
    platform_spend_complete: bool | None
    meta_claimed_purchases: None | str
    meta_claimed_purchases_null_reason: None | str
    meta_claimed_value: None | str
    meta_claimed_cost_per_result: None | str
    meta_claimed_cost_per_result_null_reason: None | str
    meta_attribution_settings: None | str
    meta_attribution_settings_null_reason: None | str
    basis_note: str
    data_caveat: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        level = self.level

        channel: None | str
        channel = self.channel

        currency: None | str
        currency = self.currency

        from_ = self.from_

        to = self.to

        model = self.model

        lookback_days = self.lookback_days

        conversion_kind = self.conversion_kind

        counted_appeared_in = self.counted_appeared_in

        counted_earned = self.counted_earned

        counted_earned_value: None | str
        counted_earned_value = self.counted_earned_value

        platform_spend: None | str
        platform_spend = self.platform_spend

        platform_spend_null_reason: None | str
        platform_spend_null_reason = self.platform_spend_null_reason

        platform_spend_source: None | str
        platform_spend_source = self.platform_spend_source

        platform_spend_latest_date: None | str
        platform_spend_latest_date = self.platform_spend_latest_date

        platform_spend_complete: bool | None
        platform_spend_complete = self.platform_spend_complete

        meta_claimed_purchases: None | str
        meta_claimed_purchases = self.meta_claimed_purchases

        meta_claimed_purchases_null_reason: None | str
        meta_claimed_purchases_null_reason = self.meta_claimed_purchases_null_reason

        meta_claimed_value: None | str
        meta_claimed_value = self.meta_claimed_value

        meta_claimed_cost_per_result: None | str
        meta_claimed_cost_per_result = self.meta_claimed_cost_per_result

        meta_claimed_cost_per_result_null_reason: None | str
        meta_claimed_cost_per_result_null_reason = self.meta_claimed_cost_per_result_null_reason

        meta_attribution_settings: None | str
        meta_attribution_settings = self.meta_attribution_settings

        meta_attribution_settings_null_reason: None | str
        meta_attribution_settings_null_reason = self.meta_attribution_settings_null_reason

        basis_note = self.basis_note

        data_caveat = self.data_caveat

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "level": level,
                "channel": channel,
                "currency": currency,
                "from": from_,
                "to": to,
                "model": model,
                "lookback_days": lookback_days,
                "conversion_kind": conversion_kind,
                "counted_appeared_in": counted_appeared_in,
                "counted_earned": counted_earned,
                "counted_earned_value": counted_earned_value,
                "platform_spend": platform_spend,
                "platform_spend_null_reason": platform_spend_null_reason,
                "platform_spend_source": platform_spend_source,
                "platform_spend_latest_date": platform_spend_latest_date,
                "platform_spend_complete": platform_spend_complete,
                "meta_claimed_purchases": meta_claimed_purchases,
                "meta_claimed_purchases_null_reason": meta_claimed_purchases_null_reason,
                "meta_claimed_value": meta_claimed_value,
                "meta_claimed_cost_per_result": meta_claimed_cost_per_result,
                "meta_claimed_cost_per_result_null_reason": meta_claimed_cost_per_result_null_reason,
                "meta_attribution_settings": meta_attribution_settings,
                "meta_attribution_settings_null_reason": meta_attribution_settings_null_reason,
                "basis_note": basis_note,
                "data_caveat": data_caveat,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        level = d.pop("level")

        def _parse_channel(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        channel = _parse_channel(d.pop("channel"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        from_ = d.pop("from")

        to = d.pop("to")

        model = d.pop("model")

        lookback_days = d.pop("lookback_days")

        conversion_kind = d.pop("conversion_kind")

        counted_appeared_in = d.pop("counted_appeared_in")

        counted_earned = d.pop("counted_earned")

        def _parse_counted_earned_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        counted_earned_value = _parse_counted_earned_value(d.pop("counted_earned_value"))

        def _parse_platform_spend(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        platform_spend = _parse_platform_spend(d.pop("platform_spend"))

        def _parse_platform_spend_null_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        platform_spend_null_reason = _parse_platform_spend_null_reason(d.pop("platform_spend_null_reason"))

        def _parse_platform_spend_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        platform_spend_source = _parse_platform_spend_source(d.pop("platform_spend_source"))

        def _parse_platform_spend_latest_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        platform_spend_latest_date = _parse_platform_spend_latest_date(d.pop("platform_spend_latest_date"))

        def _parse_platform_spend_complete(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        platform_spend_complete = _parse_platform_spend_complete(d.pop("platform_spend_complete"))

        def _parse_meta_claimed_purchases(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_claimed_purchases = _parse_meta_claimed_purchases(d.pop("meta_claimed_purchases"))

        def _parse_meta_claimed_purchases_null_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_claimed_purchases_null_reason = _parse_meta_claimed_purchases_null_reason(
            d.pop("meta_claimed_purchases_null_reason")
        )

        def _parse_meta_claimed_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_claimed_value = _parse_meta_claimed_value(d.pop("meta_claimed_value"))

        def _parse_meta_claimed_cost_per_result(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_claimed_cost_per_result = _parse_meta_claimed_cost_per_result(d.pop("meta_claimed_cost_per_result"))

        def _parse_meta_claimed_cost_per_result_null_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_claimed_cost_per_result_null_reason = _parse_meta_claimed_cost_per_result_null_reason(
            d.pop("meta_claimed_cost_per_result_null_reason")
        )

        def _parse_meta_attribution_settings(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_attribution_settings = _parse_meta_attribution_settings(d.pop("meta_attribution_settings"))

        def _parse_meta_attribution_settings_null_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_attribution_settings_null_reason = _parse_meta_attribution_settings_null_reason(
            d.pop("meta_attribution_settings_null_reason")
        )

        basis_note = d.pop("basis_note")

        data_caveat = d.pop("data_caveat")

        get_report_rows_channels_response_200_rows_item = cls(
            level=level,
            channel=channel,
            currency=currency,
            from_=from_,
            to=to,
            model=model,
            lookback_days=lookback_days,
            conversion_kind=conversion_kind,
            counted_appeared_in=counted_appeared_in,
            counted_earned=counted_earned,
            counted_earned_value=counted_earned_value,
            platform_spend=platform_spend,
            platform_spend_null_reason=platform_spend_null_reason,
            platform_spend_source=platform_spend_source,
            platform_spend_latest_date=platform_spend_latest_date,
            platform_spend_complete=platform_spend_complete,
            meta_claimed_purchases=meta_claimed_purchases,
            meta_claimed_purchases_null_reason=meta_claimed_purchases_null_reason,
            meta_claimed_value=meta_claimed_value,
            meta_claimed_cost_per_result=meta_claimed_cost_per_result,
            meta_claimed_cost_per_result_null_reason=meta_claimed_cost_per_result_null_reason,
            meta_attribution_settings=meta_attribution_settings,
            meta_attribution_settings_null_reason=meta_attribution_settings_null_reason,
            basis_note=basis_note,
            data_caveat=data_caveat,
        )

        get_report_rows_channels_response_200_rows_item.additional_properties = d
        return get_report_rows_channels_response_200_rows_item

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
