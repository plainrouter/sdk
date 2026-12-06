from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_account_inventory_response_200_summary_tag_coverage_counts import (
        GetAccountInventoryResponse200SummaryTagCoverageCounts,
    )
    from ..models.get_account_inventory_response_200_summary_tag_coverage_spend_minor import (
        GetAccountInventoryResponse200SummaryTagCoverageSpendMinor,
    )
    from ..models.get_account_inventory_response_200_summary_tag_coverage_window import (
        GetAccountInventoryResponse200SummaryTagCoverageWindow,
    )


T = TypeVar("T", bound="GetAccountInventoryResponse200SummaryTagCoverage")


@_attrs_define
class GetAccountInventoryResponse200SummaryTagCoverage:
    """
    Attributes:
        counts (GetAccountInventoryResponse200SummaryTagCoverageCounts):
        running_ads (int): Current ACTIVE inventory count; does not filter the spend population.
        currency (None | str):
        window (GetAccountInventoryResponse200SummaryTagCoverageWindow):
        spend_minor (GetAccountInventoryResponse200SummaryTagCoverageSpendMinor): Exact ISO currency minor-unit integer
            strings for every ad with metrics in the last seven complete account-local days, regardless of current status. A
            date is read only when coverage was checked at least ten minutes after its next local midnight; absent ad rows
            on read dates mean zero. Null when a date, amount or currency is unusable. Unchecked includes unmirrored ads and
            unrecognized stored tag states.
        coverage_basis_points (int | None): Tagged spend divided by total spend, rounded down in basis points. Null for
            incomplete or zero total spend.
        missing_days (int):
        missing_ad_days (int):
        missing_dates (list[str]):
        unreadable_spend_ad_days (int):
    """

    counts: GetAccountInventoryResponse200SummaryTagCoverageCounts
    running_ads: int
    currency: None | str
    window: GetAccountInventoryResponse200SummaryTagCoverageWindow
    spend_minor: GetAccountInventoryResponse200SummaryTagCoverageSpendMinor
    coverage_basis_points: int | None
    missing_days: int
    missing_ad_days: int
    missing_dates: list[str]
    unreadable_spend_ad_days: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        counts = self.counts.to_dict()

        running_ads = self.running_ads

        currency: None | str
        currency = self.currency

        window = self.window.to_dict()

        spend_minor = self.spend_minor.to_dict()

        coverage_basis_points: int | None
        coverage_basis_points = self.coverage_basis_points

        missing_days = self.missing_days

        missing_ad_days = self.missing_ad_days

        missing_dates = self.missing_dates

        unreadable_spend_ad_days = self.unreadable_spend_ad_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "counts": counts,
                "running_ads": running_ads,
                "currency": currency,
                "window": window,
                "spend_minor": spend_minor,
                "coverage_basis_points": coverage_basis_points,
                "missing_days": missing_days,
                "missing_ad_days": missing_ad_days,
                "missing_dates": missing_dates,
                "unreadable_spend_ad_days": unreadable_spend_ad_days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_account_inventory_response_200_summary_tag_coverage_counts import (
            GetAccountInventoryResponse200SummaryTagCoverageCounts,
        )
        from ..models.get_account_inventory_response_200_summary_tag_coverage_spend_minor import (
            GetAccountInventoryResponse200SummaryTagCoverageSpendMinor,
        )
        from ..models.get_account_inventory_response_200_summary_tag_coverage_window import (
            GetAccountInventoryResponse200SummaryTagCoverageWindow,
        )

        d = dict(src_dict)
        counts = GetAccountInventoryResponse200SummaryTagCoverageCounts.from_dict(d.pop("counts"))

        running_ads = d.pop("running_ads")

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        window = GetAccountInventoryResponse200SummaryTagCoverageWindow.from_dict(d.pop("window"))

        spend_minor = GetAccountInventoryResponse200SummaryTagCoverageSpendMinor.from_dict(d.pop("spend_minor"))

        def _parse_coverage_basis_points(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        coverage_basis_points = _parse_coverage_basis_points(d.pop("coverage_basis_points"))

        missing_days = d.pop("missing_days")

        missing_ad_days = d.pop("missing_ad_days")

        missing_dates = cast(list[str], d.pop("missing_dates"))

        unreadable_spend_ad_days = d.pop("unreadable_spend_ad_days")

        get_account_inventory_response_200_summary_tag_coverage = cls(
            counts=counts,
            running_ads=running_ads,
            currency=currency,
            window=window,
            spend_minor=spend_minor,
            coverage_basis_points=coverage_basis_points,
            missing_days=missing_days,
            missing_ad_days=missing_ad_days,
            missing_dates=missing_dates,
            unreadable_spend_ad_days=unreadable_spend_ad_days,
        )

        get_account_inventory_response_200_summary_tag_coverage.additional_properties = d
        return get_account_inventory_response_200_summary_tag_coverage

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
