from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_route_not_found import ApiRouteNotFound
from ...models.creative_url_import_read import CreativeUrlImportRead
from ...models.error_message import ErrorMessage
from ...models.validation_error import ValidationError
from ...types import Response


def _get_kwargs(
    workspace: int,
    import_: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/workspaces/{workspace}/admin/creatives/imports/{import_}".format(
            workspace=quote(str(workspace), safe=""),
            import_=quote(str(import_), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiRouteNotFound | ErrorMessage | CreativeUrlImportRead | ErrorMessage | ValidationError | None:
    if response.status_code == 200:
        response_200 = CreativeUrlImportRead.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiRouteNotFound | ErrorMessage | CreativeUrlImportRead | ErrorMessage | ValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    workspace: int,
    import_: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiRouteNotFound | ErrorMessage | CreativeUrlImportRead | ErrorMessage | ValidationError]:
    """Read a creative URL import

     Read the state of an import started by storing a creative from a URL. Needs the same grant as
    reading a creative. Finished imports are deleted after 30 days.

    Args:
        workspace (int):
        import_ (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiRouteNotFound | ErrorMessage | CreativeUrlImportRead | ErrorMessage | ValidationError]
    """

    kwargs = _get_kwargs(
        workspace=workspace,
        import_=import_,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace: int,
    import_: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiRouteNotFound | ErrorMessage | CreativeUrlImportRead | ErrorMessage | ValidationError | None:
    """Read a creative URL import

     Read the state of an import started by storing a creative from a URL. Needs the same grant as
    reading a creative. Finished imports are deleted after 30 days.

    Args:
        workspace (int):
        import_ (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiRouteNotFound | ErrorMessage | CreativeUrlImportRead | ErrorMessage | ValidationError
    """

    return sync_detailed(
        workspace=workspace,
        import_=import_,
        client=client,
    ).parsed


async def asyncio_detailed(
    workspace: int,
    import_: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiRouteNotFound | ErrorMessage | CreativeUrlImportRead | ErrorMessage | ValidationError]:
    """Read a creative URL import

     Read the state of an import started by storing a creative from a URL. Needs the same grant as
    reading a creative. Finished imports are deleted after 30 days.

    Args:
        workspace (int):
        import_ (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiRouteNotFound | ErrorMessage | CreativeUrlImportRead | ErrorMessage | ValidationError]
    """

    kwargs = _get_kwargs(
        workspace=workspace,
        import_=import_,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace: int,
    import_: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiRouteNotFound | ErrorMessage | CreativeUrlImportRead | ErrorMessage | ValidationError | None:
    """Read a creative URL import

     Read the state of an import started by storing a creative from a URL. Needs the same grant as
    reading a creative. Finished imports are deleted after 30 days.

    Args:
        workspace (int):
        import_ (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiRouteNotFound | ErrorMessage | CreativeUrlImportRead | ErrorMessage | ValidationError
    """

    return (
        await asyncio_detailed(
            workspace=workspace,
            import_=import_,
            client=client,
        )
    ).parsed
