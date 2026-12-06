from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_cac_by_channel_response_200_spend_accounts_item_reporting_date_range_type_0 import (
        GetCacByChannelResponse200SpendAccountsItemReportingDateRangeType0,
    )


T = TypeVar("T", bound="GetCacByChannelResponse200SpendAccountsItem")


@_attrs_define
class GetCacByChannelResponse200SpendAccountsItem:
    """
    Attributes:
        platform_ad_account_id (int):
        platform (str):
        timezone (None | str):
        reporting_date_range (GetCacByChannelResponse200SpendAccountsItemReportingDateRangeType0 | None):
        latest_spend_date (None | str):
        earliest_spend_date (None | str):
        spend_days (int):
        source_table (None | str):
        unavailable_reason (None | str):
    """

    platform_ad_account_id: int
    platform: str
    timezone: None | str
    reporting_date_range: GetCacByChannelResponse200SpendAccountsItemReportingDateRangeType0 | None
    latest_spend_date: None | str
    earliest_spend_date: None | str
    spend_days: int
    source_table: None | str
    unavailable_reason: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_cac_by_channel_response_200_spend_accounts_item_reporting_date_range_type_0 import (
            GetCacByChannelResponse200SpendAccountsItemReportingDateRangeType0,
        )

        platform_ad_account_id = self.platform_ad_account_id

        platform = self.platform

        timezone: None | str
        timezone = self.timezone

        reporting_date_range: dict[str, Any] | None
        if isinstance(self.reporting_date_range, GetCacByChannelResponse200SpendAccountsItemReportingDateRangeType0):
            reporting_date_range = self.reporting_date_range.to_dict()
        else:
            reporting_date_range = self.reporting_date_range

        latest_spend_date: None | str
        latest_spend_date = self.latest_spend_date

        earliest_spend_date: None | str
        earliest_spend_date = self.earliest_spend_date

        spend_days = self.spend_days

        source_table: None | str
        source_table = self.source_table

        unavailable_reason: None | str
        unavailable_reason = self.unavailable_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform_ad_account_id": platform_ad_account_id,
                "platform": platform,
                "timezone": timezone,
                "reporting_date_range": reporting_date_range,
                "latest_spend_date": latest_spend_date,
                "earliest_spend_date": earliest_spend_date,
                "spend_days": spend_days,
                "source_table": source_table,
                "unavailable_reason": unavailable_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_cac_by_channel_response_200_spend_accounts_item_reporting_date_range_type_0 import (
            GetCacByChannelResponse200SpendAccountsItemReportingDateRangeType0,
        )

        d = dict(src_dict)
        platform_ad_account_id = d.pop("platform_ad_account_id")

        platform = d.pop("platform")

        def _parse_timezone(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        timezone = _parse_timezone(d.pop("timezone"))

        def _parse_reporting_date_range(
            data: object,
        ) -> GetCacByChannelResponse200SpendAccountsItemReportingDateRangeType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reporting_date_range_type_0 = (
                    GetCacByChannelResponse200SpendAccountsItemReportingDateRangeType0.from_dict(data)
                )

                return reporting_date_range_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCacByChannelResponse200SpendAccountsItemReportingDateRangeType0 | None, data)

        reporting_date_range = _parse_reporting_date_range(d.pop("reporting_date_range"))

        def _parse_latest_spend_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        latest_spend_date = _parse_latest_spend_date(d.pop("latest_spend_date"))

        def _parse_earliest_spend_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        earliest_spend_date = _parse_earliest_spend_date(d.pop("earliest_spend_date"))

        spend_days = d.pop("spend_days")

        def _parse_source_table(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source_table = _parse_source_table(d.pop("source_table"))

        def _parse_unavailable_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unavailable_reason = _parse_unavailable_reason(d.pop("unavailable_reason"))

        get_cac_by_channel_response_200_spend_accounts_item = cls(
            platform_ad_account_id=platform_ad_account_id,
            platform=platform,
            timezone=timezone,
            reporting_date_range=reporting_date_range,
            latest_spend_date=latest_spend_date,
            earliest_spend_date=earliest_spend_date,
            spend_days=spend_days,
            source_table=source_table,
            unavailable_reason=unavailable_reason,
        )

        get_cac_by_channel_response_200_spend_accounts_item.additional_properties = d
        return get_cac_by_channel_response_200_spend_accounts_item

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
