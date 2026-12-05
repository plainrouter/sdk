from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_route_not_found import ApiRouteNotFound
from ...models.error_message import ErrorMessage
from ...models.get_report_rows_monthly_statements_response_200 import GetReportRowsMonthlyStatementsResponse200
from ...models.validation_error import ValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    workspace: int,
    *,
    from_: None | str | Unset = UNSET,
    to: None | str | Unset = UNSET,
    limit: int | Unset = 12,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_from_: None | str | Unset
    if isinstance(from_, Unset):
        json_from_ = UNSET
    else:
        json_from_ = from_
    params["from"] = json_from_

    json_to: None | str | Unset
    if isinstance(to, Unset):
        json_to = UNSET
    else:
        json_to = to
    params["to"] = json_to

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/workspaces/{workspace}/admin/report-rows/monthly-statements".format(
            workspace=quote(str(workspace), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsMonthlyStatementsResponse200 | ValidationError | None
):
    if response.status_code == 200:
        response_200 = GetReportRowsMonthlyStatementsResponse200.from_dict(response.json())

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
) -> Response[
    ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsMonthlyStatementsResponse200 | ValidationError
]:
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
    from_: None | str | Unset = UNSET,
    to: None | str | Unset = UNSET,
    limit: int | Unset = 12,
) -> Response[
    ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsMonthlyStatementsResponse200 | ValidationError
]:
    """Report rows: frozen monthly statements

     The monthly-statements read as flat rows, one per statement line, for a reporting connector. Cached
    for a few minutes until new data lands.

    Args:
        workspace (int):
        from_ (None | str | Unset):
        to (None | str | Unset):
        limit (int | Unset):  Default: 12.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsMonthlyStatementsResponse200 | ValidationError]
    """

    kwargs = _get_kwargs(
        workspace=workspace,
        from_=from_,
        to=to,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace: int,
    *,
    client: AuthenticatedClient,
    from_: None | str | Unset = UNSET,
    to: None | str | Unset = UNSET,
    limit: int | Unset = 12,
) -> (
    ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsMonthlyStatementsResponse200 | ValidationError | None
):
    """Report rows: frozen monthly statements

     The monthly-statements read as flat rows, one per statement line, for a reporting connector. Cached
    for a few minutes until new data lands.

    Args:
        workspace (int):
        from_ (None | str | Unset):
        to (None | str | Unset):
        limit (int | Unset):  Default: 12.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsMonthlyStatementsResponse200 | ValidationError
    """

    return sync_detailed(
        workspace=workspace,
        client=client,
        from_=from_,
        to=to,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    workspace: int,
    *,
    client: AuthenticatedClient,
    from_: None | str | Unset = UNSET,
    to: None | str | Unset = UNSET,
    limit: int | Unset = 12,
) -> Response[
    ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsMonthlyStatementsResponse200 | ValidationError
]:
    """Report rows: frozen monthly statements

     The monthly-statements read as flat rows, one per statement line, for a reporting connector. Cached
    for a few minutes until new data lands.

    Args:
        workspace (int):
        from_ (None | str | Unset):
        to (None | str | Unset):
        limit (int | Unset):  Default: 12.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsMonthlyStatementsResponse200 | ValidationError]
    """

    kwargs = _get_kwargs(
        workspace=workspace,
        from_=from_,
        to=to,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace: int,
    *,
    client: AuthenticatedClient,
    from_: None | str | Unset = UNSET,
    to: None | str | Unset = UNSET,
    limit: int | Unset = 12,
) -> (
    ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsMonthlyStatementsResponse200 | ValidationError | None
):
    """Report rows: frozen monthly statements

     The monthly-statements read as flat rows, one per statement line, for a reporting connector. Cached
    for a few minutes until new data lands.

    Args:
        workspace (int):
        from_ (None | str | Unset):
        to (None | str | Unset):
        limit (int | Unset):  Default: 12.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsMonthlyStatementsResponse200 | ValidationError
    """

    return (
        await asyncio_detailed(
            workspace=workspace,
            client=client,
            from_=from_,
            to=to,
            limit=limit,
        )
    ).parsed
