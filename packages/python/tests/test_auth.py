from __future__ import annotations

import json
from typing import Any, cast

import httpx
import pytest

from plainrouter import Client, create_client, list_events
from plainrouter.generated.api.action_proposal_api import actions_api_propose
from plainrouter.generated.api.agent_context import agent_context as agent_context_api
from plainrouter.generated.api.creative import (
    launch_creatives_index,
    show_creative_url_import,
    store_creative_from_url,
)
from plainrouter.generated.api.meta_inventory_exposure import get_account_inventory, get_inventory_metrics
from plainrouter.generated.models import (
    ActionProposalInput,
    ActionProposalInputTargetSource,
    ApiRouteNotFound,
    CreativeUrlImportRead,
    CreativeUrlImportReadImportCreativeType0,
    CreativeUrlImportReadImportErrorType0,
    CreativeUrlImportReadImportStatus,
    ErrorMessage,
    GetAccountInventoryResponse404Type1,
    StoreCreativeFromUrlBody,
    StoreCreativeFromUrlBodyTags,
)


def test_sync_client_injects_signal_tracker_bearer_token() -> None:
    observed: list[httpx.Request] = []

    def handle(request: httpx.Request) -> httpx.Response:
        observed.append(request)
        return httpx.Response(401, json={"message": "Unauthenticated."})

    client = create_client("sync-secret", httpx_args={"transport": httpx.MockTransport(handle)})
    list_events.sync_detailed(client=client)

    assert observed[0].headers["Authorization"] == "Bearer sync-secret"


def test_client_uses_a_30_second_default_timeout() -> None:
    client = create_client(
        "timeout-secret", httpx_args={"transport": httpx.MockTransport(lambda request: httpx.Response(200))}
    )

    timeout = client.get_httpx_client().timeout

    assert timeout.connect == 30.0
    assert timeout.read == 30.0
    assert timeout.write == 30.0
    assert timeout.pool == 30.0


def test_client_accepts_an_explicit_no_timeout_configuration() -> None:
    client = create_client(
        "timeout-secret",
        timeout=httpx.Timeout(None),
        httpx_args={"transport": httpx.MockTransport(lambda request: httpx.Response(200))},
    )

    timeout = client.get_httpx_client().timeout

    assert timeout.connect is None
    assert timeout.read is None
    assert timeout.write is None
    assert timeout.pool is None


async def test_async_client_injects_signal_tracker_bearer_token() -> None:
    observed: list[httpx.Request] = []
    bodies: list[bytes] = []

    def handle(request: httpx.Request) -> httpx.Response:
        observed.append(request)
        bodies.append(request.read())
        return httpx.Response(401, json={"message": "Unauthenticated."})

    client = create_client(
        "async-secret",
        base_url="https://example.test/api/v1",
        httpx_args={"transport": httpx.MockTransport(handle)},
    )
    await list_events.asyncio_detailed(client=client)

    assert observed[0].headers["Authorization"] == "Bearer async-secret"
    assert len(observed) == 1

    def proposal(limit: int) -> ActionProposalInput:
        return ActionProposalInput(
            actions=[],
            rationale="Read the proposal page.",
            idempotency_key="integer-test",
            evidence=[],
            target_source=ActionProposalInputTargetSource.HUMAN_SUPPLIED,
            limit=limit,
        )

    with pytest.raises(TypeError, match="limit"):
        actions_api_propose.sync_detailed(1, client=client, body=proposal(True))
    with pytest.raises(TypeError, match="limit"):
        await actions_api_propose.asyncio_detailed(1, client=client, body=proposal(True))
    with pytest.raises(TypeError, match="workspace"):
        actions_api_propose.sync_detailed(True, client=client, body=proposal(1))
    with pytest.raises(TypeError, match="page"):
        launch_creatives_index.sync_detailed(1, client=client, page=True)
    with pytest.raises(TypeError, match="page"):
        await launch_creatives_index.asyncio_detailed(1, client=client, page=True)
    with pytest.raises(TypeError, match="limit"):
        client.get_httpx_client().post(
            "/agent/workspaces/1/actions", json={"limit": True}, headers={"Content-Type": "text/plain"}
        )
    with pytest.raises(TypeError, match="limit"):
        client.get_httpx_client().post(
            "/agent/workspaces/1/actions", json={"limit": True}, headers={"Content-Type": "multipart/form-data"}
        )
    assert len(observed) == 1

    for value in (1, cast(int, "12")):
        actions_api_propose.sync_detailed(1, client=client, body=proposal(value))
        await actions_api_propose.asyncio_detailed(1, client=client, body=proposal(value))

    assert len(observed) == 5
    assert [json.loads(body)["limit"] for body in bodies[1:3]] == [1, 1]
    assert [json.loads(body)["limit"] for body in bodies[3:5]] == ["12", "12"]
    client.get_httpx_client().close()
    await client.get_async_httpx_client().aclose()


@pytest.mark.parametrize("name", ["Accept", "ACCEPT", "accept"])
@pytest.mark.parametrize("accept", [None, "text/html", "*/*"])
async def test_json_accept_default_and_override_sync_and_async(name: str, accept: str | None) -> None:
    observed: list[str] = []

    def handle(request: httpx.Request) -> httpx.Response:
        observed.append(request.headers["Accept"])
        return httpx.Response(401, json={"message": "Unauthenticated."})

    client = create_client("test", httpx_args={"transport": httpx.MockTransport(handle)})
    configured = client.with_headers({name: accept}) if accept is not None else client
    with configured:
        list_events.sync_detailed(client=configured)
    async with configured:
        await list_events.asyncio_detailed(client=configured)
    assert observed == [accept or "application/json"] * 2


@pytest.mark.parametrize("status", [300, 301, 302, 303, 304, 307, 308, 399])
@pytest.mark.parametrize("follow", [False, True])
async def test_redirect_raises_before_parsing_or_following_sync_and_async(status: int, follow: bool) -> None:
    observed: list[httpx.Request] = []

    def handle(request: httpx.Request) -> httpx.Response:
        observed.append(request)
        return httpx.Response(status, text="<html>Redirect</html>", headers={"Location": "/html"})

    client = create_client("test", follow_redirects=follow, httpx_args={"transport": httpx.MockTransport(handle)})
    with client:
        with pytest.raises(httpx.HTTPStatusError) as sync_error:
            list_events.sync_detailed(client=client)
    async with client:
        with pytest.raises(httpx.HTTPStatusError) as async_error:
            await list_events.asyncio_detailed(client=client)
    for error in (sync_error.value, async_error.value):
        assert error.response.status_code == status
        assert error.response.headers["Location"] == "/html"
    assert len(observed) == 2


@pytest.mark.parametrize(
    "name,injected,anonymous,accept",
    [
        ("Accept", False, False, "text/csv"),
        ("ACCEPT", False, False, "text/csv"),
        ("accept", False, False, "text/csv"),
        ("dual", False, False, "text/csv"),
        ("dual", False, True, "text/csv"),
        ("dual", True, False, "text/csv"),
        ("dual", True, True, "text/csv"),
        ("dual", True, False, "*/*"),
        ("dual", True, True, "*/*"),
    ],
)
async def test_repeated_header_overrides_and_derivation_do_not_duplicate_headers(
    name: str, injected: bool, anonymous: bool, accept: str
) -> None:
    requests: list[httpx.Request] = []

    def handle(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(401, json={"message": "Unauthenticated."})

    transport = httpx.MockTransport(handle)
    client = (
        Client(base_url="https://example.test", httpx_args={"transport": transport})
        if anonymous
        else create_client("derived-test", base_url="https://example.test", httpx_args={"transport": transport})
    )
    if injected:
        headers = {"Accept": "*/*", "Authorization": "Bearer derived-test"}
        client.set_httpx_client(httpx.Client(base_url="https://example.test", headers=headers, transport=transport))
        client.set_async_httpx_client(
            httpx.AsyncClient(base_url="https://example.test", headers=headers, transport=transport)
        )
    list_events.sync_detailed(client=client)
    await list_events.asyncio_detailed(client=client)
    if name == "dual":
        derived = client.with_headers(
            {
                "accept": "text/html",
                "Accept": accept,
                "authorization": "Bearer ignored",
                "Authorization": "Bearer derived-test",
            }
        )
    else:
        derived = client.with_headers({name: "text/html"}).with_headers({name.swapcase(): accept})
    if name == "dual":
        list_events.sync_detailed(client=client)
        await list_events.asyncio_detailed(client=client)
    variants = [derived, derived.with_timeout(httpx.Timeout(10)), derived.with_cookies({"test": "cookie"})]
    for variant in variants:
        list_events.sync_detailed(client=variant)
        await list_events.asyncio_detailed(client=variant)
    assert len(requests) == (10 if name == "dual" else 8)
    for request in requests[:2]:
        assert [value for key, value in request.headers.raw if key.lower() == b"accept"] == [b"application/json"]
    for request in requests[2:]:
        assert [value for key, value in request.headers.raw if key.lower() == b"accept"] == [accept.encode()]
        assert [value for key, value in request.headers.raw if key.lower() == b"authorization"] == [
            b"Bearer derived-test"
        ]
    for variant in [client, *variants]:
        variant.get_httpx_client().close()
        await variant.get_async_httpx_client().aclose()


@pytest.mark.parametrize("accept", [None, "*/*", "application/vnd.x+json"])
async def test_injected_clients_apply_json_default_and_preserve_custom_accept(accept: str | None) -> None:
    requests: list[httpx.Request] = []

    def handle(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(401, json={"message": "Unauthenticated."})

    headers = {} if accept is None else {"Accept": accept}
    client = create_client("injected-test")
    client.set_httpx_client(
        httpx.Client(base_url="https://example.test", headers=headers, transport=httpx.MockTransport(handle))
    )
    client.set_async_httpx_client(
        httpx.AsyncClient(base_url="https://example.test", headers=headers, transport=httpx.MockTransport(handle))
    )
    with client:
        list_events.sync_detailed(client=client)
    async with client:
        await list_events.asyncio_detailed(client=client)
    expected = "application/vnd.x+json" if accept == "application/vnd.x+json" else "application/json"
    assert len(requests) == 2
    for request in requests:
        assert [value.decode() for key, value in request.headers.raw if key.lower() == b"accept"] == [expected]


async def test_new_workspace_404_operations_parse_api_route_not_found_in_all_call_modes() -> None:
    observed: list[tuple[str, str]] = []

    def handle(request: httpx.Request) -> httpx.Response:
        assert request.url.host == "127.0.0.1"
        path = request.url.path.removeprefix("/api/v1")
        observed.append((request.method, path))
        return httpx.Response(
            404,
            json={
                "error": {
                    "code": "api_route_not_found",
                    "message": "Workspace is nonexistent, inaccessible or noncanonical.",
                    "resolution": "Check the workspace selector and retry.",
                },
                "request": {"method": request.method, "path": path},
                "resources": {"documentation": "https://plainrouter.com/docs", "openapi": "https://plainrouter.com/openapi.json"},
            },
        )

    transport = httpx.MockTransport(handle)
    client = create_client(
        "workspace-404-test",
        base_url="http://127.0.0.1:4567/api/v1",
        httpx_args={"transport": transport},
    )

    for result in [
        agent_context_api.sync(client=client),
        agent_context_api.sync_detailed(client=client).parsed,
    ]:
        assert isinstance(result, ApiRouteNotFound)
        assert result.error.code.value == "api_route_not_found"

    async with client:
        context = await agent_context_api.asyncio(client=client)
        context_response = await agent_context_api.asyncio_detailed(client=client)

    for result in [context, context_response.parsed]:
        assert isinstance(result, ApiRouteNotFound)
        assert result.error.code.value == "api_route_not_found"
    assert context_response.status_code == 404
    assert observed == [
        ("GET", "/agent/context"),
        ("GET", "/agent/context"),
        ("GET", "/agent/context"),
        ("GET", "/agent/context"),
    ]


@pytest.mark.parametrize("operation,account_missing", [
    ("context", False),
    ("inventory", False), ("inventory", True),
    ("metrics", False), ("metrics", True),
])
async def test_inventory_404_bodies_parse_in_all_call_modes(
    operation: str, account_missing: bool,
) -> None:
    observed: list[tuple[str, str]] = []

    def handle(request: httpx.Request) -> httpx.Response:
        assert request.url.host == "127.0.0.1"
        path = request.url.path.removeprefix("/api/v1")
        observed.append((request.method, path))
        return httpx.Response(
            404,
            json={"message": "Account not found."} if account_missing else {
                "error": {
                    "code": "api_route_not_found",
                    "message": "Workspace is nonexistent, inaccessible or noncanonical.",
                    "resolution": "Check the workspace selector and retry.",
                },
                "request": {"method": request.method, "path": path},
                "resources": {"documentation": "https://plainrouter.com/docs", "openapi": "https://plainrouter.com/openapi.json"},
            },
        )

    transport = httpx.MockTransport(handle)
    client = create_client(
        "workspace-404-test",
        base_url="http://127.0.0.1:4567/api/v1",
        httpx_args={"transport": transport},
    )

    cases: dict[str, tuple[Any, dict[str, Any], str]] = {
        "context": (agent_context_api, {}, "/agent/context"),
        "inventory": (get_account_inventory, {"workspace": 1, "account_id": "123"}, "/workspaces/1/admin/ad-accounts/123/inventory"),
        "metrics": (get_inventory_metrics, {"workspace": 1, "account_id": "123"}, "/workspaces/1/admin/ad-accounts/123/inventory/metrics"),
    }
    api, arguments, path = cases[operation]
    results = [api.sync(client=client, **arguments), api.sync_detailed(client=client, **arguments).parsed]
    async with client:
        results.append(await api.asyncio(client=client, **arguments))
        response = await api.asyncio_detailed(client=client, **arguments)
        results.append(response.parsed)
    assert response.status_code == 404
    for result in results:
        if account_missing:
            assert isinstance(result, ErrorMessage if operation == "metrics" else GetAccountInventoryResponse404Type1)
            assert result.message == "Account not found."
        else:
            assert isinstance(result, ApiRouteNotFound)
            assert result.error.code.value == "api_route_not_found"
    assert observed == [("GET", path)] * 4


async def test_store_creative_from_url_returns_202_pending_import() -> None:
    observed: list[httpx.Request] = []
    pending_payload = {
        "import": {
            "id": "01jtest0000000000000000001",
            "status": "pending",
            "outcome": None,
            "creative": None,
            "error": None,
            "created_at": "2026-12-05T12:00:00Z",
            "updated_at": "2026-12-05T12:00:00Z",
        }
    }

    def handle(request: httpx.Request) -> httpx.Response:
        observed.append(request)
        return httpx.Response(202, json=pending_payload)

    client = create_client(
        "creative-writer-test-token",
        base_url="https://example.test/api/v1",
        httpx_args={"transport": httpx.MockTransport(handle)},
    )
    body = StoreCreativeFromUrlBody(
        url="https://cdn.example.test/ad.jpg",
        source_ref="brief-1",
        tags=StoreCreativeFromUrlBodyTags(generator="studio-a", generator_job="render-42"),
    )

    sync_response = store_creative_from_url.sync_detailed(1, client=client, body=body)
    async with client:
        async_response = await store_creative_from_url.asyncio_detailed(1, client=client, body=body)

    for response in (sync_response, async_response):
        assert response.status_code == 202
        assert isinstance(response.parsed, CreativeUrlImportRead)
        assert response.parsed.import_.id == "01jtest0000000000000000001"
        assert response.parsed.import_.status == CreativeUrlImportReadImportStatus.PENDING
        assert response.parsed.import_.outcome is None
        assert response.parsed.import_.creative is None
        assert response.parsed.import_.error is None
    assert len(observed) == 2
    for request in observed:
        assert request.method == "POST"
        assert str(request.url) == "https://example.test/api/v1/workspaces/1/admin/creatives/from-url"
        assert request.headers["Authorization"] == "Bearer creative-writer-test-token"
        assert json.loads(request.content) == {
            "url": "https://cdn.example.test/ad.jpg",
            "source_ref": "brief-1",
            "tags": {"generator": "studio-a", "generator_job": "render-42"},
        }
    client.get_httpx_client().close()


async def test_show_creative_url_import_reads_done_and_failed_states() -> None:
    observed: list[tuple[str, str]] = []
    done_payload = {
        "import": {
            "id": "01jtest0000000000000000001",
            "status": "done",
            "outcome": "created",
            "creative": {
                "id": "01jtest0000000000000000099",
                "fingerprint": "sha256:abc123",
                "type": "image",
                "mime_type": "image/jpeg",
                "byte_size": 4096,
                "width": 1080,
                "height": 1080,
                "aspect_ratio": 1.0,
                "duration_ms": None,
                "original_filename": "ad.jpg",
                "source_ref": "brief-1",
                "tags": {"generator": "studio-a", "generator_job": "render-42"},
                "status": "draft",
                "created_at": "2026-12-05T12:00:01Z",
                "updated_at": "2026-12-05T12:00:01Z",
            },
            "error": None,
            "created_at": "2026-12-05T12:00:00Z",
            "updated_at": "2026-12-05T12:00:01Z",
        }
    }
    failed_payload = {
        "import": {
            "id": "01jtest0000000000000000002",
            "status": "failed",
            "outcome": None,
            "creative": None,
            "error": {
                "code": "content_byte_cap_exceeded",
                "message": "The downloaded file exceeded the size limit.",
            },
            "created_at": "2026-12-05T12:00:00Z",
            "updated_at": "2026-12-05T12:00:02Z",
        }
    }

    def handle(request: httpx.Request) -> httpx.Response:
        observed.append((request.method, str(request.url)))
        payload = failed_payload if str(request.url).endswith("/01jtest0000000000000000002") else done_payload
        return httpx.Response(200, json=payload)

    client = create_client(
        "creative-reader-test-token",
        base_url="https://example.test/api/v1",
        httpx_args={"transport": httpx.MockTransport(handle)},
    )

    done_response = show_creative_url_import.sync_detailed(
        1, "01jtest0000000000000000001", client=client
    )
    async with client:
        failed_response = await show_creative_url_import.asyncio_detailed(
            1, "01jtest0000000000000000002", client=client
        )

    assert done_response.status_code == 200
    assert isinstance(done_response.parsed, CreativeUrlImportRead)
    assert done_response.parsed.import_.status == CreativeUrlImportReadImportStatus.DONE
    assert done_response.parsed.import_.outcome is not None
    assert done_response.parsed.import_.outcome.value == "created"
    assert isinstance(done_response.parsed.import_.creative, CreativeUrlImportReadImportCreativeType0)
    assert done_response.parsed.import_.creative.id == "01jtest0000000000000000099"

    assert failed_response.status_code == 200
    assert isinstance(failed_response.parsed, CreativeUrlImportRead)
    assert failed_response.parsed.import_.status == CreativeUrlImportReadImportStatus.FAILED
    assert failed_response.parsed.import_.creative is None
    assert isinstance(failed_response.parsed.import_.error, CreativeUrlImportReadImportErrorType0)
    assert failed_response.parsed.import_.error.code == "content_byte_cap_exceeded"
    assert failed_response.parsed.import_.error.message == "The downloaded file exceeded the size limit."

    assert observed == [
        ("GET", "https://example.test/api/v1/workspaces/1/admin/creatives/imports/01jtest0000000000000000001"),
        ("GET", "https://example.test/api/v1/workspaces/1/admin/creatives/imports/01jtest0000000000000000002"),
    ]
    client.get_httpx_client().close()
