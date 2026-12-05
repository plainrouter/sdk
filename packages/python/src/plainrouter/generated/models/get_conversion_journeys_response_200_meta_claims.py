from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.get_conversion_journeys_response_200_meta_claims_accounts_item import (
        GetConversionJourneysResponse200MetaClaimsAccountsItem,
    )


T = TypeVar("T", bound="GetConversionJourneysResponse200MetaClaims")


@_attrs_define
class GetConversionJourneysResponse200MetaClaims:
    """
    Attributes:
        basis_note (str):
        label (str):
        basis (str):
        accounts (list[GetConversionJourneysResponse200MetaClaimsAccountsItem]):
    """

    basis_note: str
    label: str
    basis: str
    accounts: list[GetConversionJourneysResponse200MetaClaimsAccountsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        basis_note = self.basis_note

        label = self.label

        basis = self.basis

        accounts = []
        for accounts_item_data in self.accounts:
            accounts_item = accounts_item_data.to_dict()
            accounts.append(accounts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "basis_note": basis_note,
                "label": label,
                "basis": basis,
                "accounts": accounts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_conversion_journeys_response_200_meta_claims_accounts_item import (
            GetConversionJourneysResponse200MetaClaimsAccountsItem,
        )

        d = dict(src_dict)
        basis_note = d.pop("basis_note")

        label = d.pop("label")

        basis = d.pop("basis")

        accounts = []
        _accounts = d.pop("accounts")
        for accounts_item_data in _accounts:
            accounts_item = GetConversionJourneysResponse200MetaClaimsAccountsItem.from_dict(accounts_item_data)

            accounts.append(accounts_item)

        get_conversion_journeys_response_200_meta_claims = cls(
            basis_note=basis_note,
            label=label,
            basis=basis,
            accounts=accounts,
        )

        get_conversion_journeys_response_200_meta_claims.additional_properties = d
        return get_conversion_journeys_response_200_meta_claims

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
