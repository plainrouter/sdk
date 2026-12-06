from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_arrivals_comparison_response_200_arrivals import GetArrivalsComparisonResponse200Arrivals
    from ..models.get_arrivals_comparison_response_200_channel_subset import (
        GetArrivalsComparisonResponse200ChannelSubset,
    )
    from ..models.get_arrivals_comparison_response_200_conversions import GetArrivalsComparisonResponse200Conversions
    from ..models.get_arrivals_comparison_response_200_coverage import GetArrivalsComparisonResponse200Coverage
    from ..models.get_arrivals_comparison_response_200_period import GetArrivalsComparisonResponse200Period
    from ..models.get_arrivals_comparison_response_200_platform_daily_item import (
        GetArrivalsComparisonResponse200PlatformDailyItem,
    )
    from ..models.get_arrivals_comparison_response_200_platform_spend_type_0 import (
        GetArrivalsComparisonResponse200PlatformSpendType0,
    )
    from ..models.get_arrivals_comparison_response_200_purchases_type_0 import (
        GetArrivalsComparisonResponse200PurchasesType0,
    )
    from ..models.get_arrivals_comparison_response_200_today_so_far import GetArrivalsComparisonResponse200TodaySoFar
    from ..models.get_arrivals_comparison_response_200_verified_revenue import (
        GetArrivalsComparisonResponse200VerifiedRevenue,
    )


T = TypeVar("T", bound="GetArrivalsComparisonResponse200")


@_attrs_define
class GetArrivalsComparisonResponse200:
    """
    Attributes:
        coverage (GetArrivalsComparisonResponse200Coverage): The same coverage block as MCP: YYYY-MM-DD dates in
            timezone for Meta and UTC for counted/revenue starts, nulls with reasons, a maximum of 31 unread dates with
            their full count, and a separate seven-complete-day untagged-spend window; the block names its account and the
            other read accounts it does not cover, and revenue starts use stored webhook and active connection records
            clamped to retention; null basis points mean unknown.
        workspace_id (int):
        status (str):
        connection_status (str):
        status_message (None | str):
        basis_note (str): Explains the different counting bases; returned verbatim from the MCP read.
        period (GetArrivalsComparisonResponse200Period):
        conversions (GetArrivalsComparisonResponse200Conversions):
        arrivals (GetArrivalsComparisonResponse200Arrivals):
        today_so_far (GetArrivalsComparisonResponse200TodaySoFar):
        claimed_clicks (int | None):
        claimed_clicks_label (str):
        claimed_clicks_outbound_since (str):
        claimed_clicks_caveat (str):
        platform_impressions (int | None):
        platform_daily (list[GetArrivalsComparisonResponse200PlatformDailyItem]):
        claimed_clicks_source (None | str):
        claimed_clicks_last_read_at (None | str):
        platform_spend (GetArrivalsComparisonResponse200PlatformSpendType0 | None):
        difference (int | None):
        verified_revenue (GetArrivalsComparisonResponse200VerifiedRevenue):
        channel_subset (GetArrivalsComparisonResponse200ChannelSubset):
        purchases (GetArrivalsComparisonResponse200PurchasesType0 | None):
    """

    coverage: GetArrivalsComparisonResponse200Coverage
    workspace_id: int
    status: str
    connection_status: str
    status_message: None | str
    basis_note: str
    period: GetArrivalsComparisonResponse200Period
    conversions: GetArrivalsComparisonResponse200Conversions
    arrivals: GetArrivalsComparisonResponse200Arrivals
    today_so_far: GetArrivalsComparisonResponse200TodaySoFar
    claimed_clicks: int | None
    claimed_clicks_label: str
    claimed_clicks_outbound_since: str
    claimed_clicks_caveat: str
    platform_impressions: int | None
    platform_daily: list[GetArrivalsComparisonResponse200PlatformDailyItem]
    claimed_clicks_source: None | str
    claimed_clicks_last_read_at: None | str
    platform_spend: GetArrivalsComparisonResponse200PlatformSpendType0 | None
    difference: int | None
    verified_revenue: GetArrivalsComparisonResponse200VerifiedRevenue
    channel_subset: GetArrivalsComparisonResponse200ChannelSubset
    purchases: GetArrivalsComparisonResponse200PurchasesType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_arrivals_comparison_response_200_platform_spend_type_0 import (
            GetArrivalsComparisonResponse200PlatformSpendType0,
        )
        from ..models.get_arrivals_comparison_response_200_purchases_type_0 import (
            GetArrivalsComparisonResponse200PurchasesType0,
        )

        coverage = self.coverage.to_dict()

        workspace_id = self.workspace_id

        status = self.status

        connection_status = self.connection_status

        status_message: None | str
        status_message = self.status_message

        basis_note = self.basis_note

        period = self.period.to_dict()

        conversions = self.conversions.to_dict()

        arrivals = self.arrivals.to_dict()

        today_so_far = self.today_so_far.to_dict()

        claimed_clicks: int | None
        claimed_clicks = self.claimed_clicks

        claimed_clicks_label = self.claimed_clicks_label

        claimed_clicks_outbound_since = self.claimed_clicks_outbound_since

        claimed_clicks_caveat = self.claimed_clicks_caveat

        platform_impressions: int | None
        platform_impressions = self.platform_impressions

        platform_daily = []
        for platform_daily_item_data in self.platform_daily:
            platform_daily_item = platform_daily_item_data.to_dict()
            platform_daily.append(platform_daily_item)

        claimed_clicks_source: None | str
        claimed_clicks_source = self.claimed_clicks_source

        claimed_clicks_last_read_at: None | str
        claimed_clicks_last_read_at = self.claimed_clicks_last_read_at

        platform_spend: dict[str, Any] | None
        if isinstance(self.platform_spend, GetArrivalsComparisonResponse200PlatformSpendType0):
            platform_spend = self.platform_spend.to_dict()
        else:
            platform_spend = self.platform_spend

        difference: int | None
        difference = self.difference

        verified_revenue = self.verified_revenue.to_dict()

        channel_subset = self.channel_subset.to_dict()

        purchases: dict[str, Any] | None
        if isinstance(self.purchases, GetArrivalsComparisonResponse200PurchasesType0):
            purchases = self.purchases.to_dict()
        else:
            purchases = self.purchases

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "coverage": coverage,
                "workspace_id": workspace_id,
                "status": status,
                "connection_status": connection_status,
                "status_message": status_message,
                "basis_note": basis_note,
                "period": period,
                "conversions": conversions,
                "arrivals": arrivals,
                "today_so_far": today_so_far,
                "claimed_clicks": claimed_clicks,
                "claimed_clicks_label": claimed_clicks_label,
                "claimed_clicks_outbound_since": claimed_clicks_outbound_since,
                "claimed_clicks_caveat": claimed_clicks_caveat,
                "platform_impressions": platform_impressions,
                "platform_daily": platform_daily,
                "claimed_clicks_source": claimed_clicks_source,
                "claimed_clicks_last_read_at": claimed_clicks_last_read_at,
                "platform_spend": platform_spend,
                "difference": difference,
                "verified_revenue": verified_revenue,
                "channel_subset": channel_subset,
                "purchases": purchases,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_arrivals_comparison_response_200_arrivals import GetArrivalsComparisonResponse200Arrivals
        from ..models.get_arrivals_comparison_response_200_channel_subset import (
            GetArrivalsComparisonResponse200ChannelSubset,
        )
        from ..models.get_arrivals_comparison_response_200_conversions import (
            GetArrivalsComparisonResponse200Conversions,
        )
        from ..models.get_arrivals_comparison_response_200_coverage import GetArrivalsComparisonResponse200Coverage
        from ..models.get_arrivals_comparison_response_200_period import GetArrivalsComparisonResponse200Period
        from ..models.get_arrivals_comparison_response_200_platform_daily_item import (
            GetArrivalsComparisonResponse200PlatformDailyItem,
        )
        from ..models.get_arrivals_comparison_response_200_platform_spend_type_0 import (
            GetArrivalsComparisonResponse200PlatformSpendType0,
        )
        from ..models.get_arrivals_comparison_response_200_purchases_type_0 import (
            GetArrivalsComparisonResponse200PurchasesType0,
        )
        from ..models.get_arrivals_comparison_response_200_today_so_far import (
            GetArrivalsComparisonResponse200TodaySoFar,
        )
        from ..models.get_arrivals_comparison_response_200_verified_revenue import (
            GetArrivalsComparisonResponse200VerifiedRevenue,
        )

        d = dict(src_dict)
        coverage = GetArrivalsComparisonResponse200Coverage.from_dict(d.pop("coverage"))

        workspace_id = d.pop("workspace_id")

        status = d.pop("status")

        connection_status = d.pop("connection_status")

        def _parse_status_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status_message = _parse_status_message(d.pop("status_message"))

        basis_note = d.pop("basis_note")

        period = GetArrivalsComparisonResponse200Period.from_dict(d.pop("period"))

        conversions = GetArrivalsComparisonResponse200Conversions.from_dict(d.pop("conversions"))

        arrivals = GetArrivalsComparisonResponse200Arrivals.from_dict(d.pop("arrivals"))

        today_so_far = GetArrivalsComparisonResponse200TodaySoFar.from_dict(d.pop("today_so_far"))

        def _parse_claimed_clicks(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        claimed_clicks = _parse_claimed_clicks(d.pop("claimed_clicks"))

        claimed_clicks_label = d.pop("claimed_clicks_label")

        claimed_clicks_outbound_since = d.pop("claimed_clicks_outbound_since")

        claimed_clicks_caveat = d.pop("claimed_clicks_caveat")

        def _parse_platform_impressions(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        platform_impressions = _parse_platform_impressions(d.pop("platform_impressions"))

        platform_daily = []
        _platform_daily = d.pop("platform_daily")
        for platform_daily_item_data in _platform_daily:
            platform_daily_item = GetArrivalsComparisonResponse200PlatformDailyItem.from_dict(platform_daily_item_data)

            platform_daily.append(platform_daily_item)

        def _parse_claimed_clicks_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        claimed_clicks_source = _parse_claimed_clicks_source(d.pop("claimed_clicks_source"))

        def _parse_claimed_clicks_last_read_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        claimed_clicks_last_read_at = _parse_claimed_clicks_last_read_at(d.pop("claimed_clicks_last_read_at"))

        def _parse_platform_spend(data: object) -> GetArrivalsComparisonResponse200PlatformSpendType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                platform_spend_type_0 = GetArrivalsComparisonResponse200PlatformSpendType0.from_dict(data)

                return platform_spend_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetArrivalsComparisonResponse200PlatformSpendType0 | None, data)

        platform_spend = _parse_platform_spend(d.pop("platform_spend"))

        def _parse_difference(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        difference = _parse_difference(d.pop("difference"))

        verified_revenue = GetArrivalsComparisonResponse200VerifiedRevenue.from_dict(d.pop("verified_revenue"))

        channel_subset = GetArrivalsComparisonResponse200ChannelSubset.from_dict(d.pop("channel_subset"))

        def _parse_purchases(data: object) -> GetArrivalsComparisonResponse200PurchasesType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                purchases_type_0 = GetArrivalsComparisonResponse200PurchasesType0.from_dict(data)

                return purchases_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetArrivalsComparisonResponse200PurchasesType0 | None, data)

        purchases = _parse_purchases(d.pop("purchases"))

        get_arrivals_comparison_response_200 = cls(
            coverage=coverage,
            workspace_id=workspace_id,
            status=status,
            connection_status=connection_status,
            status_message=status_message,
            basis_note=basis_note,
            period=period,
            conversions=conversions,
            arrivals=arrivals,
            today_so_far=today_so_far,
            claimed_clicks=claimed_clicks,
            claimed_clicks_label=claimed_clicks_label,
            claimed_clicks_outbound_since=claimed_clicks_outbound_since,
            claimed_clicks_caveat=claimed_clicks_caveat,
            platform_impressions=platform_impressions,
            platform_daily=platform_daily,
            claimed_clicks_source=claimed_clicks_source,
            claimed_clicks_last_read_at=claimed_clicks_last_read_at,
            platform_spend=platform_spend,
            difference=difference,
            verified_revenue=verified_revenue,
            channel_subset=channel_subset,
            purchases=purchases,
        )

        get_arrivals_comparison_response_200.additional_properties = d
        return get_arrivals_comparison_response_200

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
