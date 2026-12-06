from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.creative_url_import_read_import_outcome_type_1 import CreativeUrlImportReadImportOutcomeType1
from ..models.creative_url_import_read_import_outcome_type_2_type_1 import CreativeUrlImportReadImportOutcomeType2Type1
from ..models.creative_url_import_read_import_outcome_type_3_type_1 import CreativeUrlImportReadImportOutcomeType3Type1
from ..models.creative_url_import_read_import_status import CreativeUrlImportReadImportStatus

if TYPE_CHECKING:
    from ..models.creative_url_import_read_import_creative_type_0 import CreativeUrlImportReadImportCreativeType0
    from ..models.creative_url_import_read_import_error_type_0 import CreativeUrlImportReadImportErrorType0


T = TypeVar("T", bound="CreativeUrlImportReadImport")


@_attrs_define
class CreativeUrlImportReadImport:
    """
    Attributes:
        id (str):
        status (CreativeUrlImportReadImportStatus): pending while the download is queued or running, then done or
            failed. A finished import does not change again.
        outcome (CreativeUrlImportReadImportOutcomeType1 | CreativeUrlImportReadImportOutcomeType2Type1 |
            CreativeUrlImportReadImportOutcomeType3Type1 | None): Set when status is done: created for a new creative,
            duplicate when the workspace already held the same bytes.
        creative (CreativeUrlImportReadImportCreativeType0 | None): The stored creative when status is done, otherwise
            null.
        error (CreativeUrlImportReadImportErrorType0 | None): Why the import failed when status is failed, otherwise
            null. The code is one of the stable creative intake codes.
        created_at (None | str):
        updated_at (None | str):
    """

    id: str
    status: CreativeUrlImportReadImportStatus
    outcome: (
        CreativeUrlImportReadImportOutcomeType1
        | CreativeUrlImportReadImportOutcomeType2Type1
        | CreativeUrlImportReadImportOutcomeType3Type1
        | None
    )
    creative: CreativeUrlImportReadImportCreativeType0 | None
    error: CreativeUrlImportReadImportErrorType0 | None
    created_at: None | str
    updated_at: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.creative_url_import_read_import_creative_type_0 import CreativeUrlImportReadImportCreativeType0
        from ..models.creative_url_import_read_import_error_type_0 import CreativeUrlImportReadImportErrorType0

        id = self.id

        status = self.status.value

        outcome: None | str
        if isinstance(self.outcome, CreativeUrlImportReadImportOutcomeType1):
            outcome = self.outcome.value
        elif isinstance(self.outcome, CreativeUrlImportReadImportOutcomeType2Type1):
            outcome = self.outcome.value
        elif isinstance(self.outcome, CreativeUrlImportReadImportOutcomeType3Type1):
            outcome = self.outcome.value
        else:
            outcome = self.outcome

        creative: dict[str, Any] | None
        if isinstance(self.creative, CreativeUrlImportReadImportCreativeType0):
            creative = self.creative.to_dict()
        else:
            creative = self.creative

        error: dict[str, Any] | None
        if isinstance(self.error, CreativeUrlImportReadImportErrorType0):
            error = self.error.to_dict()
        else:
            error = self.error

        created_at: None | str
        created_at = self.created_at

        updated_at: None | str
        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "status": status,
                "outcome": outcome,
                "creative": creative,
                "error": error,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creative_url_import_read_import_creative_type_0 import CreativeUrlImportReadImportCreativeType0
        from ..models.creative_url_import_read_import_error_type_0 import CreativeUrlImportReadImportErrorType0

        d = dict(src_dict)
        id = d.pop("id")

        status = CreativeUrlImportReadImportStatus(d.pop("status"))

        def _parse_outcome(
            data: object,
        ) -> (
            CreativeUrlImportReadImportOutcomeType1
            | CreativeUrlImportReadImportOutcomeType2Type1
            | CreativeUrlImportReadImportOutcomeType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_1 = CreativeUrlImportReadImportOutcomeType1(data)

                return outcome_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_2_type_1 = CreativeUrlImportReadImportOutcomeType2Type1(data)

                return outcome_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_3_type_1 = CreativeUrlImportReadImportOutcomeType3Type1(data)

                return outcome_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                CreativeUrlImportReadImportOutcomeType1
                | CreativeUrlImportReadImportOutcomeType2Type1
                | CreativeUrlImportReadImportOutcomeType3Type1
                | None,
                data,
            )

        outcome = _parse_outcome(d.pop("outcome"))

        def _parse_creative(data: object) -> CreativeUrlImportReadImportCreativeType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                creative_type_0 = CreativeUrlImportReadImportCreativeType0.from_dict(data)

                return creative_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreativeUrlImportReadImportCreativeType0 | None, data)

        creative = _parse_creative(d.pop("creative"))

        def _parse_error(data: object) -> CreativeUrlImportReadImportErrorType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_0 = CreativeUrlImportReadImportErrorType0.from_dict(data)

                return error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreativeUrlImportReadImportErrorType0 | None, data)

        error = _parse_error(d.pop("error"))

        def _parse_created_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_at = _parse_created_at(d.pop("created_at"))

        def _parse_updated_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        updated_at = _parse_updated_at(d.pop("updated_at"))

        creative_url_import_read_import = cls(
            id=id,
            status=status,
            outcome=outcome,
            creative=creative,
            error=error,
            created_at=created_at,
            updated_at=updated_at,
        )

        creative_url_import_read_import.additional_properties = d
        return creative_url_import_read_import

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
