from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cookie_declaration_scans_item_scan_status import CookieDeclarationScansItemScanStatus

if TYPE_CHECKING:
    from ..models.cookie_declaration_scans_item_passes import CookieDeclarationScansItemPasses


T = TypeVar("T", bound="CookieDeclarationScansItem")


@_attrs_define
class CookieDeclarationScansItem:
    """
    Attributes:
        hostname (str):
        scan_date (datetime.datetime | None):
        scan_status (CookieDeclarationScansItemScanStatus): Unknown if any hostname lacks a successful scan; stale after
            one month or a newer unsuccessful attempt.
        last_attempt_status (None | str):
        truncated (bool):
        passes (CookieDeclarationScansItemPasses):
    """

    hostname: str
    scan_date: datetime.datetime | None
    scan_status: CookieDeclarationScansItemScanStatus
    last_attempt_status: None | str
    truncated: bool
    passes: CookieDeclarationScansItemPasses
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hostname = self.hostname

        scan_date: None | str
        if isinstance(self.scan_date, datetime.datetime):
            scan_date = self.scan_date.isoformat()
        else:
            scan_date = self.scan_date

        scan_status = self.scan_status.value

        last_attempt_status: None | str
        last_attempt_status = self.last_attempt_status

        truncated = self.truncated

        passes = self.passes.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hostname": hostname,
                "scan_date": scan_date,
                "scan_status": scan_status,
                "last_attempt_status": last_attempt_status,
                "truncated": truncated,
                "passes": passes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cookie_declaration_scans_item_passes import CookieDeclarationScansItemPasses

        d = dict(src_dict)
        hostname = d.pop("hostname")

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

        scan_status = CookieDeclarationScansItemScanStatus(d.pop("scan_status"))

        def _parse_last_attempt_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_attempt_status = _parse_last_attempt_status(d.pop("last_attempt_status"))

        truncated = d.pop("truncated")

        passes = CookieDeclarationScansItemPasses.from_dict(d.pop("passes"))

        cookie_declaration_scans_item = cls(
            hostname=hostname,
            scan_date=scan_date,
            scan_status=scan_status,
            last_attempt_status=last_attempt_status,
            truncated=truncated,
            passes=passes,
        )

        cookie_declaration_scans_item.additional_properties = d
        return cookie_declaration_scans_item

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
