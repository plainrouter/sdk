from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetReportRowsMonthlyStatementsResponse200RowsItem")


@_attrs_define
class GetReportRowsMonthlyStatementsResponse200RowsItem:
    """
    Attributes:
        month (str): Dimension.
        version (int): Dimension.
        timezone (str): Dimension.
        frozen_at (str): Dimension.
        line (str): The statement line this row holds: month, meta_currency, conversion_kind or channel. Fields of other
            lines are null.
        conversion_kind (None | str): Dimension.
        channel (None | str): Dimension.
        currency (None | str): Dimension.
        counted_arrivals (int | None): Counted by Plainrouter. Null stays null; it is never zero.
        counted_conversions (int | None): Counted by Plainrouter. Null stays null; it is never zero.
        counted_kind_conversions (int | None): Counted by Plainrouter. Null stays null; it is never zero.
        counted_unattributed (int | None): Counted by Plainrouter. Null stays null; it is never zero.
        counted_appeared_in (int | None): Counted by Plainrouter. Null stays null; it is never zero.
        counted_earned (None | str): Counted by Plainrouter. Null stays null; it is never zero.
        counted_earned_value (None | str): Counted by Plainrouter. Null stays null; it is never zero.
        meta_impressions (int | None): As Meta reports it. Null stays null; it is never zero.
        meta_clicks (int | None): As Meta reports it. Null stays null; it is never zero.
        meta_link_clicks (int | None): As Meta reports it. Null stays null; it is never zero.
        meta_claimed_purchases (None | str): As Meta reports it. Null stays null; it is never zero.
        meta_days_with_figures (int | None): As Meta reports it. Null stays null; it is never zero.
        meta_revisions (int | None): As Meta reports it. Null stays null; it is never zero.
        meta_spend (None | str): As Meta reports it. Null stays null; it is never zero.
        meta_claimed_purchase_value (None | str): As Meta reports it. Null stays null; it is never zero.
        meta_null_reason (None | str): Why the field it names is null, where the read gives a reason.
        basis_note (str): How the two counting bases differ, verbatim from the JSON read.
        data_caveat (str): What to keep in mind when charting this row, in plain sentences.
    """

    month: str
    version: int
    timezone: str
    frozen_at: str
    line: str
    conversion_kind: None | str
    channel: None | str
    currency: None | str
    counted_arrivals: int | None
    counted_conversions: int | None
    counted_kind_conversions: int | None
    counted_unattributed: int | None
    counted_appeared_in: int | None
    counted_earned: None | str
    counted_earned_value: None | str
    meta_impressions: int | None
    meta_clicks: int | None
    meta_link_clicks: int | None
    meta_claimed_purchases: None | str
    meta_days_with_figures: int | None
    meta_revisions: int | None
    meta_spend: None | str
    meta_claimed_purchase_value: None | str
    meta_null_reason: None | str
    basis_note: str
    data_caveat: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        month = self.month

        version = self.version

        timezone = self.timezone

        frozen_at = self.frozen_at

        line = self.line

        conversion_kind: None | str
        conversion_kind = self.conversion_kind

        channel: None | str
        channel = self.channel

        currency: None | str
        currency = self.currency

        counted_arrivals: int | None
        counted_arrivals = self.counted_arrivals

        counted_conversions: int | None
        counted_conversions = self.counted_conversions

        counted_kind_conversions: int | None
        counted_kind_conversions = self.counted_kind_conversions

        counted_unattributed: int | None
        counted_unattributed = self.counted_unattributed

        counted_appeared_in: int | None
        counted_appeared_in = self.counted_appeared_in

        counted_earned: None | str
        counted_earned = self.counted_earned

        counted_earned_value: None | str
        counted_earned_value = self.counted_earned_value

        meta_impressions: int | None
        meta_impressions = self.meta_impressions

        meta_clicks: int | None
        meta_clicks = self.meta_clicks

        meta_link_clicks: int | None
        meta_link_clicks = self.meta_link_clicks

        meta_claimed_purchases: None | str
        meta_claimed_purchases = self.meta_claimed_purchases

        meta_days_with_figures: int | None
        meta_days_with_figures = self.meta_days_with_figures

        meta_revisions: int | None
        meta_revisions = self.meta_revisions

        meta_spend: None | str
        meta_spend = self.meta_spend

        meta_claimed_purchase_value: None | str
        meta_claimed_purchase_value = self.meta_claimed_purchase_value

        meta_null_reason: None | str
        meta_null_reason = self.meta_null_reason

        basis_note = self.basis_note

        data_caveat = self.data_caveat

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "month": month,
                "version": version,
                "timezone": timezone,
                "frozen_at": frozen_at,
                "line": line,
                "conversion_kind": conversion_kind,
                "channel": channel,
                "currency": currency,
                "counted_arrivals": counted_arrivals,
                "counted_conversions": counted_conversions,
                "counted_kind_conversions": counted_kind_conversions,
                "counted_unattributed": counted_unattributed,
                "counted_appeared_in": counted_appeared_in,
                "counted_earned": counted_earned,
                "counted_earned_value": counted_earned_value,
                "meta_impressions": meta_impressions,
                "meta_clicks": meta_clicks,
                "meta_link_clicks": meta_link_clicks,
                "meta_claimed_purchases": meta_claimed_purchases,
                "meta_days_with_figures": meta_days_with_figures,
                "meta_revisions": meta_revisions,
                "meta_spend": meta_spend,
                "meta_claimed_purchase_value": meta_claimed_purchase_value,
                "meta_null_reason": meta_null_reason,
                "basis_note": basis_note,
                "data_caveat": data_caveat,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        month = d.pop("month")

        version = d.pop("version")

        timezone = d.pop("timezone")

        frozen_at = d.pop("frozen_at")

        line = d.pop("line")

        def _parse_conversion_kind(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        conversion_kind = _parse_conversion_kind(d.pop("conversion_kind"))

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

        def _parse_counted_arrivals(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        counted_arrivals = _parse_counted_arrivals(d.pop("counted_arrivals"))

        def _parse_counted_conversions(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        counted_conversions = _parse_counted_conversions(d.pop("counted_conversions"))

        def _parse_counted_kind_conversions(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        counted_kind_conversions = _parse_counted_kind_conversions(d.pop("counted_kind_conversions"))

        def _parse_counted_unattributed(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        counted_unattributed = _parse_counted_unattributed(d.pop("counted_unattributed"))

        def _parse_counted_appeared_in(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        counted_appeared_in = _parse_counted_appeared_in(d.pop("counted_appeared_in"))

        def _parse_counted_earned(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        counted_earned = _parse_counted_earned(d.pop("counted_earned"))

        def _parse_counted_earned_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        counted_earned_value = _parse_counted_earned_value(d.pop("counted_earned_value"))

        def _parse_meta_impressions(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        meta_impressions = _parse_meta_impressions(d.pop("meta_impressions"))

        def _parse_meta_clicks(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        meta_clicks = _parse_meta_clicks(d.pop("meta_clicks"))

        def _parse_meta_link_clicks(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        meta_link_clicks = _parse_meta_link_clicks(d.pop("meta_link_clicks"))

        def _parse_meta_claimed_purchases(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_claimed_purchases = _parse_meta_claimed_purchases(d.pop("meta_claimed_purchases"))

        def _parse_meta_days_with_figures(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        meta_days_with_figures = _parse_meta_days_with_figures(d.pop("meta_days_with_figures"))

        def _parse_meta_revisions(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        meta_revisions = _parse_meta_revisions(d.pop("meta_revisions"))

        def _parse_meta_spend(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_spend = _parse_meta_spend(d.pop("meta_spend"))

        def _parse_meta_claimed_purchase_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_claimed_purchase_value = _parse_meta_claimed_purchase_value(d.pop("meta_claimed_purchase_value"))

        def _parse_meta_null_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meta_null_reason = _parse_meta_null_reason(d.pop("meta_null_reason"))

        basis_note = d.pop("basis_note")

        data_caveat = d.pop("data_caveat")

        get_report_rows_monthly_statements_response_200_rows_item = cls(
            month=month,
            version=version,
            timezone=timezone,
            frozen_at=frozen_at,
            line=line,
            conversion_kind=conversion_kind,
            channel=channel,
            currency=currency,
            counted_arrivals=counted_arrivals,
            counted_conversions=counted_conversions,
            counted_kind_conversions=counted_kind_conversions,
            counted_unattributed=counted_unattributed,
            counted_appeared_in=counted_appeared_in,
            counted_earned=counted_earned,
            counted_earned_value=counted_earned_value,
            meta_impressions=meta_impressions,
            meta_clicks=meta_clicks,
            meta_link_clicks=meta_link_clicks,
            meta_claimed_purchases=meta_claimed_purchases,
            meta_days_with_figures=meta_days_with_figures,
            meta_revisions=meta_revisions,
            meta_spend=meta_spend,
            meta_claimed_purchase_value=meta_claimed_purchase_value,
            meta_null_reason=meta_null_reason,
            basis_note=basis_note,
            data_caveat=data_caveat,
        )

        get_report_rows_monthly_statements_response_200_rows_item.additional_properties = d
        return get_report_rows_monthly_statements_response_200_rows_item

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
