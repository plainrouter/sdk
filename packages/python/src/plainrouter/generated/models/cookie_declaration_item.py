from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cookie_declaration_item_consent_phase import CookieDeclarationItemConsentPhase
from ..models.cookie_declaration_item_party import CookieDeclarationItemParty
from ..models.cookie_declaration_item_source import CookieDeclarationItemSource
from ..models.cookie_declaration_item_type import CookieDeclarationItemType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CookieDeclarationItem")


@_attrs_define
class CookieDeclarationItem:
    """
    Attributes:
        name (str):
        provider_domain (str):
        party (CookieDeclarationItemParty):
        expiry (str): Observed UTC expiry date, Session, Until removed, or a documented conditional duration.
        purpose (None | str): Purpose from the Open Cookie Database, where available.
        consent_phase (CookieDeclarationItemConsentPhase): Scan observations use before_consent or after_accept; missing
            or invalid phases default to before_consent. Only documented transmission-gated Plainrouter entries use
            when_allowed, depending on the applicable consent policy.
        source (CookieDeclarationItemSource):
        condition (None | str): Conditions under which a documented Plainrouter entry is used.
        provider_name (None | str | Unset): Hostname projection only: catalog provider name or Plainrouter; null means
            use provider_domain.
        duration (None | str | Unset): Hostname projection only: observed session/persistent state wins over catalog
            retention. Observed session cookies use Session; persistent cookies reject session-only catalog retention.
            Otherwise catalog retention or documented Plainrouter/storage duration. Null when unknown; expiry remains the
            observed date or legacy description.
        type_ (CookieDeclarationItemType | Unset): Hostname projection only: distinguishes HTTP cookies, local storage
            and session storage.
    """

    name: str
    provider_domain: str
    party: CookieDeclarationItemParty
    expiry: str
    purpose: None | str
    consent_phase: CookieDeclarationItemConsentPhase
    source: CookieDeclarationItemSource
    condition: None | str
    provider_name: None | str | Unset = UNSET
    duration: None | str | Unset = UNSET
    type_: CookieDeclarationItemType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        provider_domain = self.provider_domain

        party = self.party.value

        expiry = self.expiry

        purpose: None | str
        purpose = self.purpose

        consent_phase = self.consent_phase.value

        source = self.source.value

        condition: None | str
        condition = self.condition

        provider_name: None | str | Unset
        if isinstance(self.provider_name, Unset):
            provider_name = UNSET
        else:
            provider_name = self.provider_name

        duration: None | str | Unset
        if isinstance(self.duration, Unset):
            duration = UNSET
        else:
            duration = self.duration

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "provider_domain": provider_domain,
                "party": party,
                "expiry": expiry,
                "purpose": purpose,
                "consent_phase": consent_phase,
                "source": source,
                "condition": condition,
            }
        )
        if provider_name is not UNSET:
            field_dict["provider_name"] = provider_name
        if duration is not UNSET:
            field_dict["duration"] = duration
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        provider_domain = d.pop("provider_domain")

        party = CookieDeclarationItemParty(d.pop("party"))

        expiry = d.pop("expiry")

        def _parse_purpose(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        purpose = _parse_purpose(d.pop("purpose"))

        consent_phase = CookieDeclarationItemConsentPhase(d.pop("consent_phase"))

        source = CookieDeclarationItemSource(d.pop("source"))

        def _parse_condition(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        condition = _parse_condition(d.pop("condition"))

        def _parse_provider_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_name = _parse_provider_name(d.pop("provider_name", UNSET))

        def _parse_duration(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        duration = _parse_duration(d.pop("duration", UNSET))

        _type_ = d.pop("type", UNSET)
        type_: CookieDeclarationItemType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = CookieDeclarationItemType(_type_)

        cookie_declaration_item = cls(
            name=name,
            provider_domain=provider_domain,
            party=party,
            expiry=expiry,
            purpose=purpose,
            consent_phase=consent_phase,
            source=source,
            condition=condition,
            provider_name=provider_name,
            duration=duration,
            type_=type_,
        )

        cookie_declaration_item.additional_properties = d
        return cookie_declaration_item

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
