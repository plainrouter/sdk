from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.action_audit_export_event import ActionAuditExportEvent


T = TypeVar("T", bound="GetAuditEventsResponse200")


@_attrs_define
class GetAuditEventsResponse200:
    """
    Attributes:
        data (list[ActionAuditExportEvent]):
        next_cursor (None | str):
        note (str): hash_version 2 uses SHA-256 of the canonical durable event fields. Null hash_version marks a legacy
            segment whose original hashes cannot be recomputed. Its single audit.legacy_checkpoint freezes a canonical
            snapshot digest of that segment. Verification covers the current database snapshot; detecting tail deletion
            requires comparing a previously saved head hash and sequence. Recognised assignments: name=value (also name[]=
            and parent[name]=) in URLs, fragments and form bodies; "name": value in JSON, including JSON nested in strings;
            name: value and name => value for compound names or quoted, bracketed or braced names; payload key names. Names
            are trimmed and matched case-insensitively: access_token, appsecret_proof, client_secret, refresh_token,
            signature, token, secret and password. Bare token, signature, secret and password colon/arrow forms require
            quotes, brackets or braces. The JSON object key code is preserved; code is redacted only as a parameter. Up to
            six rounds of JSON-escape, percent and HTML-entity decoding are applied. Recognised remaining assignments are
            exported whole as [redacted]; changed payload keys are renamed without overwriting other entries. Independently,
            substrings matching /EAA[A-Za-z0-9]{30,}/ are redacted from Meta provider response bodies before storage and
            hashing, and from exported payloads, actor names and summaries, without requiring a credential name. HTTP(S) URL
            user-info is redacted from exported payload strings, including JSON strings; an @ in a URL query or fragment
            does not trigger this user-info rule. This URL user-info rule does not change stored provider response bodies.
            thumbnail_url query strings are removed. Other encodings of non-Meta secrets are not guaranteed to be caught:
            the assignment rules do not recognise look-alike names, base64/base64url, name/value pairs, Authorization
            headers, JS hex escapes or unnamed free text. The EAA backstop covers these only where the matching token text
            is intact. A changed event includes redacted: true. Clients cannot recompute its event_hash and should use the
            verify endpoint, which checks the original stored bytes. Member export consent proof:
            signal.consent_decision_recorded and signal.consent_withdrawal_received payloads include visitor-linked
            event_id, consent_state and timestamps. event_id is pseudonymous to outsiders but may be a merchant order or
            Stripe identifier.
    """

    data: list[ActionAuditExportEvent]
    next_cursor: None | str
    note: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        next_cursor: None | str
        next_cursor = self.next_cursor

        note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
                "next_cursor": next_cursor,
                "note": note,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.action_audit_export_event import ActionAuditExportEvent

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ActionAuditExportEvent.from_dict(data_item_data)

            data.append(data_item)

        def _parse_next_cursor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        note = d.pop("note")

        get_audit_events_response_200 = cls(
            data=data,
            next_cursor=next_cursor,
            note=note,
        )

        get_audit_events_response_200.additional_properties = d
        return get_audit_events_response_200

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
