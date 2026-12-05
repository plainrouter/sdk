from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.cookie_declaration_scans_item_passes_after_accept import CookieDeclarationScansItemPassesAfterAccept
    from ..models.cookie_declaration_scans_item_passes_before_consent import (
        CookieDeclarationScansItemPassesBeforeConsent,
    )


T = TypeVar("T", bound="CookieDeclarationScansItemPasses")


@_attrs_define
class CookieDeclarationScansItemPasses:
    """
    Attributes:
        before_consent (CookieDeclarationScansItemPassesBeforeConsent):
        after_accept (CookieDeclarationScansItemPassesAfterAccept):
    """

    before_consent: CookieDeclarationScansItemPassesBeforeConsent
    after_accept: CookieDeclarationScansItemPassesAfterAccept
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        before_consent = self.before_consent.to_dict()

        after_accept = self.after_accept.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "before_consent": before_consent,
                "after_accept": after_accept,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cookie_declaration_scans_item_passes_after_accept import (
            CookieDeclarationScansItemPassesAfterAccept,
        )
        from ..models.cookie_declaration_scans_item_passes_before_consent import (
            CookieDeclarationScansItemPassesBeforeConsent,
        )

        d = dict(src_dict)
        before_consent = CookieDeclarationScansItemPassesBeforeConsent.from_dict(d.pop("before_consent"))

        after_accept = CookieDeclarationScansItemPassesAfterAccept.from_dict(d.pop("after_accept"))

        cookie_declaration_scans_item_passes = cls(
            before_consent=before_consent,
            after_accept=after_accept,
        )

        cookie_declaration_scans_item_passes.additional_properties = d
        return cookie_declaration_scans_item_passes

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
