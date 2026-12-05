from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetConversionJourneysResponse200JourneysItemTouchesItem")


@_attrs_define
class GetConversionJourneysResponse200JourneysItemTouchesItem:
    """
    Attributes:
        platform (None | str):
        campaign_id (None | str):
        ad_set_id (None | str):
        ad_id (None | str):
        utm_source (None | str):
        utm_medium (None | str):
        utm_campaign (None | str):
        occurred_at (None | str):
        share (None | str):
        value (None | str):
    """

    platform: None | str
    campaign_id: None | str
    ad_set_id: None | str
    ad_id: None | str
    utm_source: None | str
    utm_medium: None | str
    utm_campaign: None | str
    occurred_at: None | str
    share: None | str
    value: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform: None | str
        platform = self.platform

        campaign_id: None | str
        campaign_id = self.campaign_id

        ad_set_id: None | str
        ad_set_id = self.ad_set_id

        ad_id: None | str
        ad_id = self.ad_id

        utm_source: None | str
        utm_source = self.utm_source

        utm_medium: None | str
        utm_medium = self.utm_medium

        utm_campaign: None | str
        utm_campaign = self.utm_campaign

        occurred_at: None | str
        occurred_at = self.occurred_at

        share: None | str
        share = self.share

        value: None | str
        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform": platform,
                "campaign_id": campaign_id,
                "ad_set_id": ad_set_id,
                "ad_id": ad_id,
                "utm_source": utm_source,
                "utm_medium": utm_medium,
                "utm_campaign": utm_campaign,
                "occurred_at": occurred_at,
                "share": share,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_platform(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        platform = _parse_platform(d.pop("platform"))

        def _parse_campaign_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        campaign_id = _parse_campaign_id(d.pop("campaign_id"))

        def _parse_ad_set_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ad_set_id = _parse_ad_set_id(d.pop("ad_set_id"))

        def _parse_ad_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ad_id = _parse_ad_id(d.pop("ad_id"))

        def _parse_utm_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        utm_source = _parse_utm_source(d.pop("utm_source"))

        def _parse_utm_medium(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        utm_medium = _parse_utm_medium(d.pop("utm_medium"))

        def _parse_utm_campaign(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        utm_campaign = _parse_utm_campaign(d.pop("utm_campaign"))

        def _parse_occurred_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        occurred_at = _parse_occurred_at(d.pop("occurred_at"))

        def _parse_share(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        share = _parse_share(d.pop("share"))

        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))

        get_conversion_journeys_response_200_journeys_item_touches_item = cls(
            platform=platform,
            campaign_id=campaign_id,
            ad_set_id=ad_set_id,
            ad_id=ad_id,
            utm_source=utm_source,
            utm_medium=utm_medium,
            utm_campaign=utm_campaign,
            occurred_at=occurred_at,
            share=share,
            value=value,
        )

        get_conversion_journeys_response_200_journeys_item_touches_item.additional_properties = d
        return get_conversion_journeys_response_200_journeys_item_touches_item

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
