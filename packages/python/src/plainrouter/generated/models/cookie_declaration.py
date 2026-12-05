from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cookie_declaration_scan_status import CookieDeclarationScanStatus

if TYPE_CHECKING:
    from ..models.cookie_declaration_categories import CookieDeclarationCategories
    from ..models.cookie_declaration_coverage import CookieDeclarationCoverage
    from ..models.cookie_declaration_scans_item import CookieDeclarationScansItem


T = TypeVar("T", bound="CookieDeclaration")


@_attrs_define
class CookieDeclaration:
    """
    Attributes:
        scan_date (datetime.datetime | None): Date of the latest completed scan; null when no scan has completed.
            Blocked and failed scans do not replace it.
        categories (CookieDeclarationCategories):
        scan_status (CookieDeclarationScanStatus): Unknown if any hostname lacks a successful scan; stale after one
            month or a newer unsuccessful attempt.
        scans (list[CookieDeclarationScansItem]):
        coverage (CookieDeclarationCoverage):
    """

    scan_date: datetime.datetime | None
    categories: CookieDeclarationCategories
    scan_status: CookieDeclarationScanStatus
    scans: list[CookieDeclarationScansItem]
    coverage: CookieDeclarationCoverage
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scan_date: None | str
        if isinstance(self.scan_date, datetime.datetime):
            scan_date = self.scan_date.isoformat()
        else:
            scan_date = self.scan_date

        categories = self.categories.to_dict()

        scan_status = self.scan_status.value

        scans = []
        for scans_item_data in self.scans:
            scans_item = scans_item_data.to_dict()
            scans.append(scans_item)

        coverage = self.coverage.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scan_date": scan_date,
                "categories": categories,
                "scan_status": scan_status,
                "scans": scans,
                "coverage": coverage,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cookie_declaration_categories import CookieDeclarationCategories
        from ..models.cookie_declaration_coverage import CookieDeclarationCoverage
        from ..models.cookie_declaration_scans_item import CookieDeclarationScansItem

        d = dict(src_dict)

        def _parse_scan_date(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scan_date_type_0 = datetime.datetime.fromisoformat(data)

                return scan_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        scan_date = _parse_scan_date(d.pop("scan_date"))

        categories = CookieDeclarationCategories.from_dict(d.pop("categories"))

        scan_status = CookieDeclarationScanStatus(d.pop("scan_status"))

        scans = []
        _scans = d.pop("scans")
        for scans_item_data in _scans:
            scans_item = CookieDeclarationScansItem.from_dict(scans_item_data)

            scans.append(scans_item)

        coverage = CookieDeclarationCoverage.from_dict(d.pop("coverage"))

        cookie_declaration = cls(
            scan_date=scan_date,
            categories=categories,
            scan_status=scan_status,
            scans=scans,
            coverage=coverage,
        )

        cookie_declaration.additional_properties = d
        return cookie_declaration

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
