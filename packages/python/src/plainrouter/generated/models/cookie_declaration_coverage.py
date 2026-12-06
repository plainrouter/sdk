from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cookie_declaration_coverage_after_accept import CookieDeclarationCoverageAfterAccept
from ..models.cookie_declaration_coverage_before_consent import CookieDeclarationCoverageBeforeConsent

T = TypeVar("T", bound="CookieDeclarationCoverage")


@_attrs_define
class CookieDeclarationCoverage:
    """
    Attributes:
        before_consent (CookieDeclarationCoverageBeforeConsent):
        after_accept (CookieDeclarationCoverageAfterAccept):
    """

    before_consent: CookieDeclarationCoverageBeforeConsent
    after_accept: CookieDeclarationCoverageAfterAccept
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        before_consent = self.before_consent.value

        after_accept = self.after_accept.value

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
        d = dict(src_dict)
        before_consent = CookieDeclarationCoverageBeforeConsent(d.pop("before_consent"))

        after_accept = CookieDeclarationCoverageAfterAccept(d.pop("after_accept"))

        cookie_declaration_coverage = cls(
            before_consent=before_consent,
            after_accept=after_accept,
        )

        cookie_declaration_coverage.additional_properties = d
        return cookie_declaration_coverage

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
