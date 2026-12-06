from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0_activity_type_0_gap_window_type_0 import (
        GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0GapWindowType0,
    )


T = TypeVar("T", bound="GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0")


@_attrs_define
class GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0:
    """
    Attributes:
        last_error_code (None | str):
        gap_window (GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0GapWindowType0 | None):
    """

    last_error_code: None | str
    gap_window: GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0GapWindowType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0_activity_type_0_gap_window_type_0 import (
            GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0GapWindowType0,
        )

        last_error_code: None | str
        last_error_code = self.last_error_code

        gap_window: dict[str, Any] | None
        if isinstance(
            self.gap_window, GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0GapWindowType0
        ):
            gap_window = self.gap_window.to_dict()
        else:
            gap_window = self.gap_window

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "last_error_code": last_error_code,
                "gap_window": gap_window,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_monthly_statements_response_200_statements_item_coverage_meta_type_0_activity_type_0_gap_window_type_0 import (
            GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0GapWindowType0,
        )

        d = dict(src_dict)

        def _parse_last_error_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_error_code = _parse_last_error_code(d.pop("last_error_code"))

        def _parse_gap_window(
            data: object,
        ) -> GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0GapWindowType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gap_window_type_0 = (
                    GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0GapWindowType0.from_dict(
                        data
                    )
                )

                return gap_window_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetMonthlyStatementsResponse200StatementsItemCoverageMetaType0ActivityType0GapWindowType0 | None, data
            )

        gap_window = _parse_gap_window(d.pop("gap_window"))

        get_monthly_statements_response_200_statements_item_coverage_meta_type_0_activity_type_0 = cls(
            last_error_code=last_error_code,
            gap_window=gap_window,
        )

        get_monthly_statements_response_200_statements_item_coverage_meta_type_0_activity_type_0.additional_properties = d
        return get_monthly_statements_response_200_statements_item_coverage_meta_type_0_activity_type_0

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
