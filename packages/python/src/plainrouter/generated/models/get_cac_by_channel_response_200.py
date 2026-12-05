from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_cac_by_channel_response_200_channels_item import GetCacByChannelResponse200ChannelsItem
    from ..models.get_cac_by_channel_response_200_coverage import GetCacByChannelResponse200Coverage
    from ..models.get_cac_by_channel_response_200_meta_claims import GetCacByChannelResponse200MetaClaims
    from ..models.get_cac_by_channel_response_200_range_used import GetCacByChannelResponse200RangeUsed
    from ..models.get_cac_by_channel_response_200_spend import GetCacByChannelResponse200Spend
    from ..models.get_cac_by_channel_response_200_totals import GetCacByChannelResponse200Totals


T = TypeVar("T", bound="GetCacByChannelResponse200")


@_attrs_define
class GetCacByChannelResponse200:
    """
    Attributes:
        coverage (GetCacByChannelResponse200Coverage): The same coverage block as MCP: YYYY-MM-DD dates in timezone for
            Meta and UTC for counted/revenue starts, nulls with reasons, a maximum of 31 unread dates with their full count,
            and a separate seven-complete-day untagged-spend window; the block names its account and the other read accounts
            it does not cover, and revenue starts use stored webhook and active connection records clamped to retention;
            null basis points mean unknown.
        basis_note (str): Explains the different counting bases; returned verbatim from the MCP read.
        range_used (GetCacByChannelResponse200RangeUsed):
        model (str):
        lookback (int):
        level (str):
        conversion_kind (str):
        conversion_date_basis (str):
        spend_date_basis (str):
        date_alignment (str):
        channels (list[GetCacByChannelResponse200ChannelsItem]):
        totals (GetCacByChannelResponse200Totals):
        spend (GetCacByChannelResponse200Spend):
        meta_claims (GetCacByChannelResponse200MetaClaims):
    """

    coverage: GetCacByChannelResponse200Coverage
    basis_note: str
    range_used: GetCacByChannelResponse200RangeUsed
    model: str
    lookback: int
    level: str
    conversion_kind: str
    conversion_date_basis: str
    spend_date_basis: str
    date_alignment: str
    channels: list[GetCacByChannelResponse200ChannelsItem]
    totals: GetCacByChannelResponse200Totals
    spend: GetCacByChannelResponse200Spend
    meta_claims: GetCacByChannelResponse200MetaClaims
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        coverage = self.coverage.to_dict()

        basis_note = self.basis_note

        range_used = self.range_used.to_dict()

        model = self.model

        lookback = self.lookback

        level = self.level

        conversion_kind = self.conversion_kind

        conversion_date_basis = self.conversion_date_basis

        spend_date_basis = self.spend_date_basis

        date_alignment = self.date_alignment

        channels = []
        for channels_item_data in self.channels:
            channels_item = channels_item_data.to_dict()
            channels.append(channels_item)

        totals = self.totals.to_dict()

        spend = self.spend.to_dict()

        meta_claims = self.meta_claims.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "coverage": coverage,
                "basis_note": basis_note,
                "range_used": range_used,
                "model": model,
                "lookback": lookback,
                "level": level,
                "conversion_kind": conversion_kind,
                "conversion_date_basis": conversion_date_basis,
                "spend_date_basis": spend_date_basis,
                "date_alignment": date_alignment,
                "channels": channels,
                "totals": totals,
                "spend": spend,
                "meta_claims": meta_claims,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_cac_by_channel_response_200_channels_item import GetCacByChannelResponse200ChannelsItem
        from ..models.get_cac_by_channel_response_200_coverage import GetCacByChannelResponse200Coverage
        from ..models.get_cac_by_channel_response_200_meta_claims import GetCacByChannelResponse200MetaClaims
        from ..models.get_cac_by_channel_response_200_range_used import GetCacByChannelResponse200RangeUsed
        from ..models.get_cac_by_channel_response_200_spend import GetCacByChannelResponse200Spend
        from ..models.get_cac_by_channel_response_200_totals import GetCacByChannelResponse200Totals

        d = dict(src_dict)
        coverage = GetCacByChannelResponse200Coverage.from_dict(d.pop("coverage"))

        basis_note = d.pop("basis_note")

        range_used = GetCacByChannelResponse200RangeUsed.from_dict(d.pop("range_used"))

        model = d.pop("model")

        lookback = d.pop("lookback")

        level = d.pop("level")

        conversion_kind = d.pop("conversion_kind")

        conversion_date_basis = d.pop("conversion_date_basis")

        spend_date_basis = d.pop("spend_date_basis")

        date_alignment = d.pop("date_alignment")

        channels = []
        _channels = d.pop("channels")
        for channels_item_data in _channels:
            channels_item = GetCacByChannelResponse200ChannelsItem.from_dict(channels_item_data)

            channels.append(channels_item)

        totals = GetCacByChannelResponse200Totals.from_dict(d.pop("totals"))

        spend = GetCacByChannelResponse200Spend.from_dict(d.pop("spend"))

        meta_claims = GetCacByChannelResponse200MetaClaims.from_dict(d.pop("meta_claims"))

        get_cac_by_channel_response_200 = cls(
            coverage=coverage,
            basis_note=basis_note,
            range_used=range_used,
            model=model,
            lookback=lookback,
            level=level,
            conversion_kind=conversion_kind,
            conversion_date_basis=conversion_date_basis,
            spend_date_basis=spend_date_basis,
            date_alignment=date_alignment,
            channels=channels,
            totals=totals,
            spend=spend,
            meta_claims=meta_claims,
        )

        get_cac_by_channel_response_200.additional_properties = d
        return get_cac_by_channel_response_200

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
