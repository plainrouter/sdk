from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_conversion_journeys_response_200_channels_item import GetConversionJourneysResponse200ChannelsItem
    from ..models.get_conversion_journeys_response_200_coverage import GetConversionJourneysResponse200Coverage
    from ..models.get_conversion_journeys_response_200_journeys_item import GetConversionJourneysResponse200JourneysItem
    from ..models.get_conversion_journeys_response_200_meta_claims import GetConversionJourneysResponse200MetaClaims
    from ..models.get_conversion_journeys_response_200_pagination import GetConversionJourneysResponse200Pagination
    from ..models.get_conversion_journeys_response_200_range_used import GetConversionJourneysResponse200RangeUsed


T = TypeVar("T", bound="GetConversionJourneysResponse200")


@_attrs_define
class GetConversionJourneysResponse200:
    """
    Attributes:
        coverage (GetConversionJourneysResponse200Coverage): The same coverage block as MCP: YYYY-MM-DD dates in
            timezone for Meta and UTC for counted/revenue starts, nulls with reasons, a maximum of 31 unread dates with
            their full count, and a separate seven-complete-day untagged-spend window; the block names its account and the
            other read accounts it does not cover, and revenue starts use stored webhook and active connection records
            clamped to retention; null basis points mean unknown.
        basis_note (str): Explains the different counting bases; returned verbatim from the MCP read.
        range_used (GetConversionJourneysResponse200RangeUsed):
        level (str):
        channels (list[GetConversionJourneysResponse200ChannelsItem]):
        meta_claims (GetConversionJourneysResponse200MetaClaims):
        journeys (list[GetConversionJourneysResponse200JourneysItem]):
        unattributed (int):
        pagination (GetConversionJourneysResponse200Pagination):
    """

    coverage: GetConversionJourneysResponse200Coverage
    basis_note: str
    range_used: GetConversionJourneysResponse200RangeUsed
    level: str
    channels: list[GetConversionJourneysResponse200ChannelsItem]
    meta_claims: GetConversionJourneysResponse200MetaClaims
    journeys: list[GetConversionJourneysResponse200JourneysItem]
    unattributed: int
    pagination: GetConversionJourneysResponse200Pagination
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        coverage = self.coverage.to_dict()

        basis_note = self.basis_note

        range_used = self.range_used.to_dict()

        level = self.level

        channels = []
        for channels_item_data in self.channels:
            channels_item = channels_item_data.to_dict()
            channels.append(channels_item)

        meta_claims = self.meta_claims.to_dict()

        journeys = []
        for journeys_item_data in self.journeys:
            journeys_item = journeys_item_data.to_dict()
            journeys.append(journeys_item)

        unattributed = self.unattributed

        pagination = self.pagination.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "coverage": coverage,
                "basis_note": basis_note,
                "range_used": range_used,
                "level": level,
                "channels": channels,
                "meta_claims": meta_claims,
                "journeys": journeys,
                "unattributed": unattributed,
                "pagination": pagination,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_conversion_journeys_response_200_channels_item import (
            GetConversionJourneysResponse200ChannelsItem,
        )
        from ..models.get_conversion_journeys_response_200_coverage import GetConversionJourneysResponse200Coverage
        from ..models.get_conversion_journeys_response_200_journeys_item import (
            GetConversionJourneysResponse200JourneysItem,
        )
        from ..models.get_conversion_journeys_response_200_meta_claims import GetConversionJourneysResponse200MetaClaims
        from ..models.get_conversion_journeys_response_200_pagination import GetConversionJourneysResponse200Pagination
        from ..models.get_conversion_journeys_response_200_range_used import GetConversionJourneysResponse200RangeUsed

        d = dict(src_dict)
        coverage = GetConversionJourneysResponse200Coverage.from_dict(d.pop("coverage"))

        basis_note = d.pop("basis_note")

        range_used = GetConversionJourneysResponse200RangeUsed.from_dict(d.pop("range_used"))

        level = d.pop("level")

        channels = []
        _channels = d.pop("channels")
        for channels_item_data in _channels:
            channels_item = GetConversionJourneysResponse200ChannelsItem.from_dict(channels_item_data)

            channels.append(channels_item)

        meta_claims = GetConversionJourneysResponse200MetaClaims.from_dict(d.pop("meta_claims"))

        journeys = []
        _journeys = d.pop("journeys")
        for journeys_item_data in _journeys:
            journeys_item = GetConversionJourneysResponse200JourneysItem.from_dict(journeys_item_data)

            journeys.append(journeys_item)

        unattributed = d.pop("unattributed")

        pagination = GetConversionJourneysResponse200Pagination.from_dict(d.pop("pagination"))

        get_conversion_journeys_response_200 = cls(
            coverage=coverage,
            basis_note=basis_note,
            range_used=range_used,
            level=level,
            channels=channels,
            meta_claims=meta_claims,
            journeys=journeys,
            unattributed=unattributed,
            pagination=pagination,
        )

        get_conversion_journeys_response_200.additional_properties = d
        return get_conversion_journeys_response_200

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
