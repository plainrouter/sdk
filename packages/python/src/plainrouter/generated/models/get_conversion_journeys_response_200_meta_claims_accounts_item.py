from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_conversion_journeys_response_200_meta_claims_accounts_item_claimed_value_type_0 import (
        GetConversionJourneysResponse200MetaClaimsAccountsItemClaimedValueType0,
    )
    from ..models.get_conversion_journeys_response_200_meta_claims_accounts_item_reporting_date_range_type_0 import (
        GetConversionJourneysResponse200MetaClaimsAccountsItemReportingDateRangeType0,
    )


T = TypeVar("T", bound="GetConversionJourneysResponse200MetaClaimsAccountsItem")


@_attrs_define
class GetConversionJourneysResponse200MetaClaimsAccountsItem:
    """
    Attributes:
        platform_ad_account_id (int):
        timezone (None | str):
        reporting_date_range (GetConversionJourneysResponse200MetaClaimsAccountsItemReportingDateRangeType0 | None):
        claimed_purchases (None | str):
        claimed_value (GetConversionJourneysResponse200MetaClaimsAccountsItemClaimedValueType0 | list[str] | None):
        claimed_value_reason (str):
        attribution_settings (list[str]):
        stored_days (int):
        unavailable_reason (None | str):
    """

    platform_ad_account_id: int
    timezone: None | str
    reporting_date_range: GetConversionJourneysResponse200MetaClaimsAccountsItemReportingDateRangeType0 | None
    claimed_purchases: None | str
    claimed_value: GetConversionJourneysResponse200MetaClaimsAccountsItemClaimedValueType0 | list[str] | None
    claimed_value_reason: str
    attribution_settings: list[str]
    stored_days: int
    unavailable_reason: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_conversion_journeys_response_200_meta_claims_accounts_item_claimed_value_type_0 import (
            GetConversionJourneysResponse200MetaClaimsAccountsItemClaimedValueType0,
        )
        from ..models.get_conversion_journeys_response_200_meta_claims_accounts_item_reporting_date_range_type_0 import (
            GetConversionJourneysResponse200MetaClaimsAccountsItemReportingDateRangeType0,
        )

        platform_ad_account_id = self.platform_ad_account_id

        timezone: None | str
        timezone = self.timezone

        reporting_date_range: dict[str, Any] | None
        if isinstance(
            self.reporting_date_range, GetConversionJourneysResponse200MetaClaimsAccountsItemReportingDateRangeType0
        ):
            reporting_date_range = self.reporting_date_range.to_dict()
        else:
            reporting_date_range = self.reporting_date_range

        claimed_purchases: None | str
        claimed_purchases = self.claimed_purchases

        claimed_value: dict[str, Any] | list[str] | None
        if isinstance(self.claimed_value, GetConversionJourneysResponse200MetaClaimsAccountsItemClaimedValueType0):
            claimed_value = self.claimed_value.to_dict()
        elif isinstance(self.claimed_value, list):
            claimed_value = self.claimed_value

        else:
            claimed_value = self.claimed_value

        claimed_value_reason = self.claimed_value_reason

        attribution_settings = self.attribution_settings

        stored_days = self.stored_days

        unavailable_reason: None | str
        unavailable_reason = self.unavailable_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform_ad_account_id": platform_ad_account_id,
                "timezone": timezone,
                "reporting_date_range": reporting_date_range,
                "claimed_purchases": claimed_purchases,
                "claimed_value": claimed_value,
                "claimed_value_reason": claimed_value_reason,
                "attribution_settings": attribution_settings,
                "stored_days": stored_days,
                "unavailable_reason": unavailable_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_conversion_journeys_response_200_meta_claims_accounts_item_claimed_value_type_0 import (
            GetConversionJourneysResponse200MetaClaimsAccountsItemClaimedValueType0,
        )
        from ..models.get_conversion_journeys_response_200_meta_claims_accounts_item_reporting_date_range_type_0 import (
            GetConversionJourneysResponse200MetaClaimsAccountsItemReportingDateRangeType0,
        )

        d = dict(src_dict)
        platform_ad_account_id = d.pop("platform_ad_account_id")

        def _parse_timezone(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        timezone = _parse_timezone(d.pop("timezone"))

        def _parse_reporting_date_range(
            data: object,
        ) -> GetConversionJourneysResponse200MetaClaimsAccountsItemReportingDateRangeType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reporting_date_range_type_0 = (
                    GetConversionJourneysResponse200MetaClaimsAccountsItemReportingDateRangeType0.from_dict(data)
                )

                return reporting_date_range_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetConversionJourneysResponse200MetaClaimsAccountsItemReportingDateRangeType0 | None, data)

        reporting_date_range = _parse_reporting_date_range(d.pop("reporting_date_range"))

        def _parse_claimed_purchases(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        claimed_purchases = _parse_claimed_purchases(d.pop("claimed_purchases"))

        def _parse_claimed_value(
            data: object,
        ) -> GetConversionJourneysResponse200MetaClaimsAccountsItemClaimedValueType0 | list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                claimed_value_type_0 = (
                    GetConversionJourneysResponse200MetaClaimsAccountsItemClaimedValueType0.from_dict(data)
                )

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
            return cast(
                GetConversionJourneysResponse200MetaClaimsAccountsItemClaimedValueType0 | list[str] | None, data
            )

        claimed_value = _parse_claimed_value(d.pop("claimed_value"))

        claimed_value_reason = d.pop("claimed_value_reason")

        attribution_settings = cast(list[str], d.pop("attribution_settings"))

        stored_days = d.pop("stored_days")

        def _parse_unavailable_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unavailable_reason = _parse_unavailable_reason(d.pop("unavailable_reason"))

        get_conversion_journeys_response_200_meta_claims_accounts_item = cls(
            platform_ad_account_id=platform_ad_account_id,
            timezone=timezone,
            reporting_date_range=reporting_date_range,
            claimed_purchases=claimed_purchases,
            claimed_value=claimed_value,
            claimed_value_reason=claimed_value_reason,
            attribution_settings=attribution_settings,
            stored_days=stored_days,
            unavailable_reason=unavailable_reason,
        )

        get_conversion_journeys_response_200_meta_claims_accounts_item.additional_properties = d
        return get_conversion_journeys_response_200_meta_claims_accounts_item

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
