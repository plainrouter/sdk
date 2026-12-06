from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.action_audit_export_event_payload_type_0 import ActionAuditExportEventPayloadType0


T = TypeVar("T", bound="ActionAuditExportEvent")


@_attrs_define
class ActionAuditExportEvent:
    """
    Attributes:
        id (str):
        workspace_id (int):
        action_batch_id (None | str):
        proposed_action_id (None | str):
        event_type (str):
        actor_type (str):
        actor_id (None | str):
        actor_name (str): Workspace member or principal display name with substrings matching /EAA[A-Za-z0-9]{30,}/
            redacted; may contain a member email used as a display name.
        summary (str): Stored audit summary with substrings matching /EAA[A-Za-z0-9]{30,}/ redacted; some decision and
            policy events include the workspace member name.
        payload (ActionAuditExportEventPayloadType0 | list[Any] | None): Recognised assignments: name=value (also
            name[]= and parent[name]=) in URLs, fragments and form bodies; "name": value in JSON, including JSON nested in
            strings; name: value and name => value for compound names or quoted, bracketed or braced names; payload key
            names. Names are trimmed and matched case-insensitively: access_token, appsecret_proof, client_secret,
            refresh_token, signature, token, secret and password. Bare token, signature, secret and password colon/arrow
            forms require quotes, brackets or braces. The JSON object key code is preserved; code is redacted only as a
            parameter. Up to six rounds of JSON-escape, percent and HTML-entity decoding are applied. Recognised remaining
            assignments are exported whole as [redacted]; changed payload keys are renamed without overwriting other
            entries. Independently, substrings matching /EAA[A-Za-z0-9]{30,}/ are redacted from Meta provider response
            bodies before storage and hashing, and from exported payloads, actor names and summaries, without requiring a
            credential name. HTTP(S) URL user-info is redacted from exported payload strings, including JSON strings; an @
            in a URL query or fragment does not trigger this user-info rule. This URL user-info rule does not change stored
            provider response bodies. thumbnail_url query strings are removed. Other encodings of non-Meta secrets are not
            guaranteed to be caught: the assignment rules do not recognise look-alike names, base64/base64url, name/value
            pairs, Authorization headers, JS hex escapes or unnamed free text. The EAA backstop covers these only where the
            matching token text is intact. signal.consent_decision_recorded and signal.consent_withdrawal_received include
            pseudonymous event_id, consent_state (including captured_at and provenance) and event timestamps; withdrawals
            also include withdrawal_received_at and audience_removal_deadline. event_id can be a merchant order or Stripe
            identifier; this proof is not anonymous.
        sequence (int):
        previous_hash (None | str):
        event_hash (str):
        hash_version (int | None):
        created_at (datetime.datetime):
        redacted (bool | Unset): Present and true when output redaction changed this payload, actor name or summary. Its
            event_hash covers the original stored bytes: clients cannot recompute it from this event and should use the
            verify endpoint.
    """

    id: str
    workspace_id: int
    action_batch_id: None | str
    proposed_action_id: None | str
    event_type: str
    actor_type: str
    actor_id: None | str
    actor_name: str
    summary: str
    payload: ActionAuditExportEventPayloadType0 | list[Any] | None
    sequence: int
    previous_hash: None | str
    event_hash: str
    hash_version: int | None
    created_at: datetime.datetime
    redacted: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.action_audit_export_event_payload_type_0 import ActionAuditExportEventPayloadType0

        id = self.id

        workspace_id = self.workspace_id

        action_batch_id: None | str
        action_batch_id = self.action_batch_id

        proposed_action_id: None | str
        proposed_action_id = self.proposed_action_id

        event_type = self.event_type

        actor_type = self.actor_type

        actor_id: None | str
        actor_id = self.actor_id

        actor_name = self.actor_name

        summary = self.summary

        payload: dict[str, Any] | list[Any] | None
        if isinstance(self.payload, ActionAuditExportEventPayloadType0):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, list):
            payload = self.payload

        else:
            payload = self.payload

        sequence = self.sequence

        previous_hash: None | str
        previous_hash = self.previous_hash

        event_hash = self.event_hash

        hash_version: int | None
        hash_version = self.hash_version

        created_at = self.created_at.isoformat()

        redacted = self.redacted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "workspace_id": workspace_id,
                "action_batch_id": action_batch_id,
                "proposed_action_id": proposed_action_id,
                "event_type": event_type,
                "actor_type": actor_type,
                "actor_id": actor_id,
                "actor_name": actor_name,
                "summary": summary,
                "payload": payload,
                "sequence": sequence,
                "previous_hash": previous_hash,
                "event_hash": event_hash,
                "hash_version": hash_version,
                "created_at": created_at,
            }
        )
        if redacted is not UNSET:
            field_dict["redacted"] = redacted

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.action_audit_export_event_payload_type_0 import ActionAuditExportEventPayloadType0

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspace_id")

        def _parse_action_batch_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        action_batch_id = _parse_action_batch_id(d.pop("action_batch_id"))

        def _parse_proposed_action_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        proposed_action_id = _parse_proposed_action_id(d.pop("proposed_action_id"))

        event_type = d.pop("event_type")

        actor_type = d.pop("actor_type")

        def _parse_actor_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        actor_id = _parse_actor_id(d.pop("actor_id"))

        actor_name = d.pop("actor_name")

        summary = d.pop("summary")

        def _parse_payload(data: object) -> ActionAuditExportEventPayloadType0 | list[Any] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payload_type_0 = ActionAuditExportEventPayloadType0.from_dict(data)

                return payload_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                payload_type_1 = cast(list[Any], data)

                return payload_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActionAuditExportEventPayloadType0 | list[Any] | None, data)

        payload = _parse_payload(d.pop("payload"))

        sequence = d.pop("sequence")

        def _parse_previous_hash(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        previous_hash = _parse_previous_hash(d.pop("previous_hash"))

        event_hash = d.pop("event_hash")

        def _parse_hash_version(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        hash_version = _parse_hash_version(d.pop("hash_version"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        redacted = d.pop("redacted", UNSET)

        action_audit_export_event = cls(
            id=id,
            workspace_id=workspace_id,
            action_batch_id=action_batch_id,
            proposed_action_id=proposed_action_id,
            event_type=event_type,
            actor_type=actor_type,
            actor_id=actor_id,
            actor_name=actor_name,
            summary=summary,
            payload=payload,
            sequence=sequence,
            previous_hash=previous_hash,
            event_hash=event_hash,
            hash_version=hash_version,
            created_at=created_at,
            redacted=redacted,
        )

        action_audit_export_event.additional_properties = d
        return action_audit_export_event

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
