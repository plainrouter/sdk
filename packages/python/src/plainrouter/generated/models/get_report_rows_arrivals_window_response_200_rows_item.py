from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetReportRowsArrivalsWindowResponse200RowsItem")


@_attrs_define
class GetReportRowsArrivalsWindowResponse200RowsItem:
    """
    Attributes:
        window (str): The fixed window: 7_days, 30_days, 90_days or 12_months.
        since (str): Dimension.
        until (str): Dimension.
        timezone (str): Dimension.
        ad_account_id (int | None): Dimension.
        status (str): Dimension.
        connection_status (str): Dimension.
        currency (None | str): Dimension.
        counted_arrivals (int | None): Counted by Plainrouter. Null stays null; it is never zero.
        counted_arrivals_null_reason (None | str): Why the field it names is null, where the read gives a reason.
        counted_conversions (int | None): Counted by Plainrouter. Null stays null; it is never zero.
        counted_conversions_null_reason (None | str): Why the field it names is null, where the read gives a reason.
        meta_claimed_clicks (int | None): As Meta reports it. Null stays null; it is never zero.
        meta_claimed_clicks_null_reason (None | str): Why the field it names is null, where the read gives a reason.
        meta_claimed_clicks_source (None | str): As Meta reports it. Null stays null; it is never zero.
        meta_claimed_clicks_last_read_at (None | str): As Meta reports it. Null stays null; it is never zero.
        meta_impressions (int | None): As Meta reports it. Null stays null; it is never zero.
        meta_spend (None | str): As Meta reports it. Null stays null; it is never zero.
        meta_spend_null_reason (None | str): Why the field it names is null, where the read gives a reason.
        counted_minus_meta_claimed_clicks (int | None): counted_arrivals minus meta_claimed_clicks, as the arrivals
            comparison computes it; positive means more arrivals.
        counted_minus_meta_claimed_clicks_null_reason (None | str): Why the field it names is null, where the read gives
            a reason.
        basis_note (str): How the two counting bases differ, verbatim from the JSON read.
        data_caveat (str): What to keep in mind when charting this row, in plain sentences.
    """

    window: str
    since: str
    until: str
    timezone: str
    ad_account_id: int | None
    status: str
    connection_status: str
    currency: None | str
    counted_arrivals: int | None
    counted_arrivals_null_reason: None | str
    counted_conversions: int | None
    counted_conversions_null_reason: None | str
    meta_claimed_clicks: int | None
    meta_claimed_clicks_null_reason: None | str
    meta_claimed_clicks_source: None | str
    meta_claimed_clicks_last_read_at: None | str
    meta_impressions: int | None
    meta_spend: None | str
    meta_spend_null_reason: None | str
    counted_minus_meta_claimed_clicks: int | None
    counted_minus_meta_claimed_clicks_null_reason: None | str
    basis_note: str
    data_caveat: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        window = self.window

        since = self.since

        until = self.until

        timezone = self.timezone

        ad_account_id: int | None
        ad_account_id = self.ad_account_id

        status = self.status

        connection_status = self.connection_status

        currency: None | str
        currency = self.currency

        counted_arrivals: int | None
        counted_arrivals = self.counted_arrivals

        counted_arrivals_null_reason: None | str
        counted_arrivals_null_reason = self.counted_arrivals_null_reason

        counted_conversions: int | None
        counted_conversions = self.counted_conversions

        counted_conversions_null_reason: None | str
        counted_conversions_null_reason = self.counted_conversions_null_reason

        meta_claimed_clicks: int | None
        meta_claimed_clicks = self.meta_claimed_clicks

        meta_claimed_clicks_null_reason: None | str
        meta_claimed_clicks_null_reason = self.meta_claimed_clicks_null_reason

        meta_claimed_clicks_source: None | str
        meta_claimed_clicks_source = self.meta_claimed_clicks_source

        meta_claimed_clicks_last_read_at: None | str
        meta_claimed_clicks_last_read_at = self.meta_claimed_clicks_last_read_at

        meta_impressions: int | None
        meta_impressions = self.meta_impressions

        meta_spend: None | str
        meta_spend = self.meta_spend

        meta_spend_null_reason: None | str
        meta_spend_null_reason = self.meta_spend_null_reason

        counted_minus_meta_claimed_clicks: int | None
        counted_minus_meta_claimed_clicks = self.counted_minus_meta_claimed_clicks

        counted_minus_meta_claimed_clicks_null_reason: None | str
        counted_minus_meta_claimed_clicks_null_reason = self.counted_minus_meta_claimed_clicks_null_reason

        basis_note = self.basis_note

        data_caveat = self.data_caveat

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "window": window,
                "since": since,
                "until": until,
                "timezone": timezone,
                "ad_account_id": ad_account_id,
                "status": status,
                "connection_status": connection_status,
                "currency": currency,
                "counted_arrivals": counted_arrivals,
                "counted_arrivals_null_reason": counted_arrivals_null_reason,
                "counted_conversions": counted_conversions,
                "counted_conversions_null_reason": counted_conversions_null_reason,
                "meta_claimed_clicks": meta_claimed_clicks,
                "meta_claimed_clicks_null_reason": meta_claimed_clicks_null_reason,
                "meta_claimed_clicks_source": meta_claimed_clicks_source,
                "meta_claimed_clicks_last_read_at": meta_claimed_clicks_last_read_at,
                "meta_impressions": meta_impressions,
                "meta_spend": meta_spend,
                "meta_spend_null_reason": meta_spend_null_reason,
                "counted_minus_meta_claimed_clicks": counted_minus_meta_claimed_clicks,
                "counted_minus_meta_claimed_clicks_null_reason": counted_minus_meta_claimed_clicks_null_reason,
                "basis_note": basis_note,
                "data_caveat": data_caveat,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        window = d.pop("window")

        since = d.pop("since")

        until = d.pop("until")

        timezone = d.pop("timezone")

        def _parse_ad_account_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        ad_account_id = _parse_ad_account_id(d.pop("ad_account_id"))

        status = d.pop("status")

        connection_status = d.pop("connection_status")

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        def _parse_counted_arrivals(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        counted_arrivals = _parse_counted_arrivals(d.pop("counted_arrivals"))

        def _parse_counted_arrivals_null_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        counted_arrivals_null_reason = _parse_counted_arrivals_null_reason(d.pop("counted_arrivals_null_reason"))

        def _parse_counted_conversions(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        counted_conversions = _parse_counted_conversions(d.pop("counted_conversions"))

        def _parse_counted_conversions_null_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        counted_conversions_null_reason = _parse_counted_conversions_null_reason(
            d.pop("counted_conversions_null_reason")
        )

        def _parse_meta_claimed_clicks(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        meta_claimed_clicks = _parse_meta_claimed_clicks(d.pop("meta_claimed_clicks"))

        def _parse_meta_claimed_clicks_null_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_claimed_clicks_null_reason = _parse_meta_claimed_clicks_null_reason(
            d.pop("meta_claimed_clicks_null_reason")
        )

        def _parse_meta_claimed_clicks_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_claimed_clicks_source = _parse_meta_claimed_clicks_source(d.pop("meta_claimed_clicks_source"))

        def _parse_meta_claimed_clicks_last_read_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_claimed_clicks_last_read_at = _parse_meta_claimed_clicks_last_read_at(
            d.pop("meta_claimed_clicks_last_read_at")
        )

        def _parse_meta_impressions(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        meta_impressions = _parse_meta_impressions(d.pop("meta_impressions"))

        def _parse_meta_spend(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_spend = _parse_meta_spend(d.pop("meta_spend"))

        def _parse_meta_spend_null_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_spend_null_reason = _parse_meta_spend_null_reason(d.pop("meta_spend_null_reason"))

        def _parse_counted_minus_meta_claimed_clicks(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        counted_minus_meta_claimed_clicks = _parse_counted_minus_meta_claimed_clicks(
            d.pop("counted_minus_meta_claimed_clicks")
        )

        def _parse_counted_minus_meta_claimed_clicks_null_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        counted_minus_meta_claimed_clicks_null_reason = _parse_counted_minus_meta_claimed_clicks_null_reason(
            d.pop("counted_minus_meta_claimed_clicks_null_reason")
        )

        basis_note = d.pop("basis_note")

        data_caveat = d.pop("data_caveat")

        get_report_rows_arrivals_window_response_200_rows_item = cls(
            window=window,
            since=since,
            until=until,
            timezone=timezone,
            ad_account_id=ad_account_id,
            status=status,
            connection_status=connection_status,
            currency=currency,
            counted_arrivals=counted_arrivals,
            counted_arrivals_null_reason=counted_arrivals_null_reason,
            counted_conversions=counted_conversions,
            counted_conversions_null_reason=counted_conversions_null_reason,
            meta_claimed_clicks=meta_claimed_clicks,
            meta_claimed_clicks_null_reason=meta_claimed_clicks_null_reason,
            meta_claimed_clicks_source=meta_claimed_clicks_source,
            meta_claimed_clicks_last_read_at=meta_claimed_clicks_last_read_at,
            meta_impressions=meta_impressions,
            meta_spend=meta_spend,
            meta_spend_null_reason=meta_spend_null_reason,
            counted_minus_meta_claimed_clicks=counted_minus_meta_claimed_clicks,
            counted_minus_meta_claimed_clicks_null_reason=counted_minus_meta_claimed_clicks_null_reason,
            basis_note=basis_note,
            data_caveat=data_caveat,
        )

        get_report_rows_arrivals_window_response_200_rows_item.additional_properties = d
        return get_report_rows_arrivals_window_response_200_rows_item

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
