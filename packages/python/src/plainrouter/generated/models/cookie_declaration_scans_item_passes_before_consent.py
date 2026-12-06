from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cookie_declaration_scans_item_passes_before_consent_status import (
    CookieDeclarationScansItemPassesBeforeConsentStatus,
)

T = TypeVar("T", bound="CookieDeclarationScansItemPassesBeforeConsent")


@_attrs_define
class CookieDeclarationScansItemPassesBeforeConsent:
    """
    Attributes:
        status (CookieDeclarationScansItemPassesBeforeConsentStatus):
        pages_scanned (int):
        error_code (None | str):
    """

    status: CookieDeclarationScansItemPassesBeforeConsentStatus
    pages_scanned: int
    error_code: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        pages_scanned = self.pages_scanned

        error_code: None | str
        error_code = self.error_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "pages_scanned": pages_scanned,
                "error_code": error_code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = CookieDeclarationScansItemPassesBeforeConsentStatus(d.pop("status"))

        pages_scanned = d.pop("pages_scanned")

        def _parse_error_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_code = _parse_error_code(d.pop("error_code"))

        cookie_declaration_scans_item_passes_before_consent = cls(
            status=status,
            pages_scanned=pages_scanned,
            error_code=error_code,
        )

        cookie_declaration_scans_item_passes_before_consent.additional_properties = d
        return cookie_declaration_scans_item_passes_before_consent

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
