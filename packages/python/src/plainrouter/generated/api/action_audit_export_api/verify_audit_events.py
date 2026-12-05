from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_route_not_found import ApiRouteNotFound
from ...models.error_message import ErrorMessage
from ...models.validation_error import ValidationError
from ...models.verify_audit_events_response_200 import VerifyAuditEventsResponse200
from ...types import Response


def _get_kwargs(
    workspace: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/workspaces/{workspace}/admin/audit-events/verify".format(
            workspace=quote(str(workspace), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiRouteNotFound | ErrorMessage | ErrorMessage | ValidationError | VerifyAuditEventsResponse200 | None:
    if response.status_code == 200:
        response_200 = VerifyAuditEventsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorMessage.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorMessage.from_dict(response.json())

        return response_403

    if response.status_code == 404:

        def _parse_response_404(data: object) -> ApiRouteNotFound | ErrorMessage:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_404_type_0 = ErrorMessage.from_dict(data)

                return response_404_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_404_type_1 = ApiRouteNotFound.from_dict(data)

            return response_404_type_1

        response_404 = _parse_response_404(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ValidationError.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ErrorMessage.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | ValidationError | VerifyAuditEventsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    workspace: int,
    *,
    client: AuthenticatedClient,
) -> Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | ValidationError | VerifyAuditEventsResponse200]:
    """Check the workspace audit hash chain

     Check the stored audit snapshot with bounded memory; compare its head hash with your saved export.
    Limited to 6/min per key and workspace. Unbound keys only.

    Args:
        workspace (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | ValidationError | VerifyAuditEventsResponse200]
    """

    kwargs = _get_kwargs(
        workspace=workspace,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace: int,
    *,
    client: AuthenticatedClient,
) -> ApiRouteNotFound | ErrorMessage | ErrorMessage | ValidationError | VerifyAuditEventsResponse200 | None:
    """Check the workspace audit hash chain

     Check the stored audit snapshot with bounded memory; compare its head hash with your saved export.
    Limited to 6/min per key and workspace. Unbound keys only.

    Args:
        workspace (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiRouteNotFound | ErrorMessage | ErrorMessage | ValidationError | VerifyAuditEventsResponse200
    """

    return sync_detailed(
        workspace=workspace,
        client=client,
    ).parsed


async def asyncio_detailed(
    workspace: int,
    *,
    client: AuthenticatedClient,
) -> Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | ValidationError | VerifyAuditEventsResponse200]:
    """Check the workspace audit hash chain

     Check the stored audit snapshot with bounded memory; compare its head hash with your saved export.
    Limited to 6/min per key and workspace. Unbound keys only.

    Args:
        workspace (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | ValidationError | VerifyAuditEventsResponse200]
    """

    kwargs = _get_kwargs(
        workspace=workspace,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace: int,
    *,
    client: AuthenticatedClient,
) -> ApiRouteNotFound | ErrorMessage | ErrorMessage | ValidationError | VerifyAuditEventsResponse200 | None:
    """Check the workspace audit hash chain

     Check the stored audit snapshot with bounded memory; compare its head hash with your saved export.
    Limited to 6/min per key and workspace. Unbound keys only.

    Args:
        workspace (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiRouteNotFound | ErrorMessage | ErrorMessage | ValidationError | VerifyAuditEventsResponse200
    """

    return (
        await asyncio_detailed(
            workspace=workspace,
            client=client,
        )
    ).parsed
