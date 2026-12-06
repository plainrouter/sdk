from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_route_not_found import ApiRouteNotFound
from ...models.error_message import ErrorMessage
from ...models.get_report_rows_arrivals_window_days import GetReportRowsArrivalsWindowDays
from ...models.get_report_rows_arrivals_window_months import GetReportRowsArrivalsWindowMonths
from ...models.get_report_rows_arrivals_window_response_200 import GetReportRowsArrivalsWindowResponse200
from ...models.validation_error import ValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    workspace: int,
    *,
    account_id: int | Unset = UNSET,
    days: GetReportRowsArrivalsWindowDays | Unset = GetReportRowsArrivalsWindowDays.VALUE_7,
    months: GetReportRowsArrivalsWindowMonths | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["account_id"] = account_id

    json_days: int | Unset = UNSET
    if not isinstance(days, Unset):
        json_days = days.value

    params["days"] = json_days

    json_months: int | Unset = UNSET
    if not isinstance(months, Unset):
        json_months = months.value

    params["months"] = json_months

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/workspaces/{workspace}/admin/report-rows/arrivals-window".format(
            workspace=quote(str(workspace), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsArrivalsWindowResponse200 | ValidationError | None:
    if response.status_code == 200:
        response_200 = GetReportRowsArrivalsWindowResponse200.from_dict(response.json())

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
    ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsArrivalsWindowResponse200 | ValidationError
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
    account_id: int | Unset = UNSET,
    days: GetReportRowsArrivalsWindowDays | Unset = GetReportRowsArrivalsWindowDays.VALUE_7,
    months: GetReportRowsArrivalsWindowMonths | Unset = UNSET,
) -> Response[
    ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsArrivalsWindowResponse200 | ValidationError
]:
    """Report rows: counted arrivals beside Meta outbound clicks

     The arrivals comparison for a fixed 7, 30 or 90 day or 12 month window as one flat row. Cached for a
    few minutes until new data lands.

    Args:
        workspace (int):
        account_id (int | Unset):
        days (GetReportRowsArrivalsWindowDays | Unset):  Default:
            GetReportRowsArrivalsWindowDays.VALUE_7.
        months (GetReportRowsArrivalsWindowMonths | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsArrivalsWindowResponse200 | ValidationError]
    """

    kwargs = _get_kwargs(
        workspace=workspace,
        account_id=account_id,
        days=days,
        months=months,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    workspace: int,
    *,
    client: AuthenticatedClient,
    account_id: int | Unset = UNSET,
    days: GetReportRowsArrivalsWindowDays | Unset = GetReportRowsArrivalsWindowDays.VALUE_7,
    months: GetReportRowsArrivalsWindowMonths | Unset = UNSET,
) -> ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsArrivalsWindowResponse200 | ValidationError | None:
    """Report rows: counted arrivals beside Meta outbound clicks

     The arrivals comparison for a fixed 7, 30 or 90 day or 12 month window as one flat row. Cached for a
    few minutes until new data lands.

    Args:
        workspace (int):
        account_id (int | Unset):
        days (GetReportRowsArrivalsWindowDays | Unset):  Default:
            GetReportRowsArrivalsWindowDays.VALUE_7.
        months (GetReportRowsArrivalsWindowMonths | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsArrivalsWindowResponse200 | ValidationError
    """

    return sync_detailed(
        workspace=workspace,
        client=client,
        account_id=account_id,
        days=days,
        months=months,
    ).parsed


async def asyncio_detailed(
    workspace: int,
    *,
    client: AuthenticatedClient,
    account_id: int | Unset = UNSET,
    days: GetReportRowsArrivalsWindowDays | Unset = GetReportRowsArrivalsWindowDays.VALUE_7,
    months: GetReportRowsArrivalsWindowMonths | Unset = UNSET,
) -> Response[
    ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsArrivalsWindowResponse200 | ValidationError
]:
    """Report rows: counted arrivals beside Meta outbound clicks

     The arrivals comparison for a fixed 7, 30 or 90 day or 12 month window as one flat row. Cached for a
    few minutes until new data lands.

    Args:
        workspace (int):
        account_id (int | Unset):
        days (GetReportRowsArrivalsWindowDays | Unset):  Default:
            GetReportRowsArrivalsWindowDays.VALUE_7.
        months (GetReportRowsArrivalsWindowMonths | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsArrivalsWindowResponse200 | ValidationError]
    """

    kwargs = _get_kwargs(
        workspace=workspace,
        account_id=account_id,
        days=days,
        months=months,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace: int,
    *,
    client: AuthenticatedClient,
    account_id: int | Unset = UNSET,
    days: GetReportRowsArrivalsWindowDays | Unset = GetReportRowsArrivalsWindowDays.VALUE_7,
    months: GetReportRowsArrivalsWindowMonths | Unset = UNSET,
) -> ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsArrivalsWindowResponse200 | ValidationError | None:
    """Report rows: counted arrivals beside Meta outbound clicks

     The arrivals comparison for a fixed 7, 30 or 90 day or 12 month window as one flat row. Cached for a
    few minutes until new data lands.

    Args:
        workspace (int):
        account_id (int | Unset):
        days (GetReportRowsArrivalsWindowDays | Unset):  Default:
            GetReportRowsArrivalsWindowDays.VALUE_7.
        months (GetReportRowsArrivalsWindowMonths | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiRouteNotFound | ErrorMessage | ErrorMessage | GetReportRowsArrivalsWindowResponse200 | ValidationError
    """

    return (
        await asyncio_detailed(
            workspace=workspace,
            client=client,
            account_id=account_id,
            days=days,
            months=months,
        )
    ).parsed
