from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_route_not_found import ApiRouteNotFound
from ...models.cookie_declaration import CookieDeclaration
from ...models.error_message import ErrorMessage
from ...models.validation_error import ValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    publishable_key: str,
    *,
    result_version: str | Unset = UNSET,
    hostname: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["result_version"] = result_version

    params["hostname"] = hostname

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cookie-declarations/{publishable_key}".format(
            publishable_key=quote(str(publishable_key), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiRouteNotFound | ErrorMessage | list[str] | CookieDeclaration | ErrorMessage | ValidationError | None:
    if response.status_code == 200:
        response_200 = CookieDeclaration.from_dict(response.json())

        return response_200

    if response.status_code == 404:

        def _parse_response_404(data: object) -> ApiRouteNotFound | ErrorMessage | list[str]:
            try:
                if not isinstance(data, list):
                    raise TypeError()
                response_404_type_0 = cast(list[str], data)

                return response_404_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_404_type_1 = ErrorMessage.from_dict(data)

                return response_404_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_404_type_2 = ApiRouteNotFound.from_dict(data)

            return response_404_type_2

        response_404 = _parse_response_404(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ValidationError.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ErrorMessage.from_dict(response.json())

        return response_429

    if response.status_code == 503:
        response_503 = ErrorMessage.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiRouteNotFound | ErrorMessage | list[str] | CookieDeclaration | ErrorMessage | ValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    publishable_key: str,
    *,
    client: AuthenticatedClient | Client,
    result_version: str | Unset = UNSET,
    hostname: str | Unset = UNSET,
) -> Response[ApiRouteNotFound | ErrorMessage | list[str] | CookieDeclaration | ErrorMessage | ValidationError]:
    """Read the public cookie declaration

     Public cookie inventory from per-host scans and documented Plainrouter entries. Reports freshness
    and consent-phase coverage; never returns values.

    Args:
        publishable_key (str):
        result_version (str | Unset):
        hostname (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiRouteNotFound | ErrorMessage | list[str] | CookieDeclaration | ErrorMessage | ValidationError]
    """

    kwargs = _get_kwargs(
        publishable_key=publishable_key,
        result_version=result_version,
        hostname=hostname,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    publishable_key: str,
    *,
    client: AuthenticatedClient | Client,
    result_version: str | Unset = UNSET,
    hostname: str | Unset = UNSET,
) -> ApiRouteNotFound | ErrorMessage | list[str] | CookieDeclaration | ErrorMessage | ValidationError | None:
    """Read the public cookie declaration

     Public cookie inventory from per-host scans and documented Plainrouter entries. Reports freshness
    and consent-phase coverage; never returns values.

    Args:
        publishable_key (str):
        result_version (str | Unset):
        hostname (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiRouteNotFound | ErrorMessage | list[str] | CookieDeclaration | ErrorMessage | ValidationError
    """

    return sync_detailed(
        publishable_key=publishable_key,
        client=client,
        result_version=result_version,
        hostname=hostname,
    ).parsed


async def asyncio_detailed(
    publishable_key: str,
    *,
    client: AuthenticatedClient | Client,
    result_version: str | Unset = UNSET,
    hostname: str | Unset = UNSET,
) -> Response[ApiRouteNotFound | ErrorMessage | list[str] | CookieDeclaration | ErrorMessage | ValidationError]:
    """Read the public cookie declaration

     Public cookie inventory from per-host scans and documented Plainrouter entries. Reports freshness
    and consent-phase coverage; never returns values.

    Args:
        publishable_key (str):
        result_version (str | Unset):
        hostname (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiRouteNotFound | ErrorMessage | list[str] | CookieDeclaration | ErrorMessage | ValidationError]
    """

    kwargs = _get_kwargs(
        publishable_key=publishable_key,
        result_version=result_version,
        hostname=hostname,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    publishable_key: str,
    *,
    client: AuthenticatedClient | Client,
    result_version: str | Unset = UNSET,
    hostname: str | Unset = UNSET,
) -> ApiRouteNotFound | ErrorMessage | list[str] | CookieDeclaration | ErrorMessage | ValidationError | None:
    """Read the public cookie declaration

     Public cookie inventory from per-host scans and documented Plainrouter entries. Reports freshness
    and consent-phase coverage; never returns values.

    Args:
        publishable_key (str):
        result_version (str | Unset):
        hostname (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiRouteNotFound | ErrorMessage | list[str] | CookieDeclaration | ErrorMessage | ValidationError
    """

    return (
        await asyncio_detailed(
            publishable_key=publishable_key,
            client=client,
            result_version=result_version,
            hostname=hostname,
        )
    ).parsed
