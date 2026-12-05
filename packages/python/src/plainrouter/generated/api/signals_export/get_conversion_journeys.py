import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_route_not_found import ApiRouteNotFound
from ...models.error_message import ErrorMessage
from ...models.get_conversion_journeys_conversion_kinds_item import GetConversionJourneysConversionKindsItem
from ...models.get_conversion_journeys_level import GetConversionJourneysLevel
from ...models.get_conversion_journeys_lookback import GetConversionJourneysLookback
from ...models.get_conversion_journeys_model import GetConversionJourneysModel
from ...models.get_conversion_journeys_response_200 import GetConversionJourneysResponse200
from ...models.validation_error import ValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    workspace: int,
    *,
    account_id: int | Unset = UNSET,
    from_: datetime.datetime | None | Unset = UNSET,
    to: datetime.datetime | None | Unset = UNSET,
    model: GetConversionJourneysModel | Unset = GetConversionJourneysModel.POSITION_BASED,
    lookback: GetConversionJourneysLookback | Unset = GetConversionJourneysLookback.VALUE_90,
    level: GetConversionJourneysLevel | Unset = GetConversionJourneysLevel.PLATFORM,
    conversion_kinds: list[GetConversionJourneysConversionKindsItem] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["account_id"] = account_id

    json_from_: None | str | Unset
    if isinstance(from_, Unset):
        json_from_ = UNSET
    elif isinstance(from_, datetime.datetime):
        json_from_ = from_.isoformat()
    else:
        json_from_ = from_
    params["from"] = json_from_

    json_to: None | str | Unset
    if isinstance(to, Unset):
        json_to = UNSET
    elif isinstance(to, datetime.datetime):
        json_to = to.isoformat()
    else:
        json_to = to
    params["to"] = json_to

    json_model: str | Unset = UNSET
    if not isinstance(model, Unset):
        json_model = model.value

    params["model"] = json_model

    json_lookback: int | Unset = UNSET
    if not isinstance(lookback, Unset):
        json_lookback = lookback.value

    params["lookback"] = json_lookback

    json_level: str | Unset = UNSET
    if not isinstance(level, Unset):
        json_level = level.value

    params["level"] = json_level

    json_conversion_kinds: list[str] | Unset = UNSET
    if not isinstance(conversion_kinds, Unset):
        json_conversion_kinds = []
        for conversion_kinds_item_data in conversion_kinds:
            conversion_kinds_item = conversion_kinds_item_data.value
            json_conversion_kinds.append(conversion_kinds_item)

    params["conversion_kinds"] = json_conversion_kinds

    params["limit"] = limit

    json_cursor: None | str | Unset
    if isinstance(cursor, Unset):
        json_cursor = UNSET
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/workspaces/{workspace}/admin/conversion-journeys".format(
            workspace=quote(str(workspace), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiRouteNotFound | ErrorMessage | ErrorMessage | GetConversionJourneysResponse200 | ValidationError | None:
    if response.status_code == 200:
        response_200 = GetConversionJourneysResponse200.from_dict(response.json())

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
) -> Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | GetConversionJourneysResponse200 | ValidationError]:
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
    from_: datetime.datetime | None | Unset = UNSET,
    to: datetime.datetime | None | Unset = UNSET,
    model: GetConversionJourneysModel | Unset = GetConversionJourneysModel.POSITION_BASED,
    lookback: GetConversionJourneysLookback | Unset = GetConversionJourneysLookback.VALUE_90,
    level: GetConversionJourneysLevel | Unset = GetConversionJourneysLevel.PLATFORM,
    conversion_kinds: list[GetConversionJourneysConversionKindsItem] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: None | str | Unset = UNSET,
) -> Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | GetConversionJourneysResponse200 | ValidationError]:
    """Export conversion journeys

     Export the MCP journey read with basis_note and bounded paging. Account selection restricts stored
    claims; earned journeys cover the workspace.

    Args:
        workspace (int):
        account_id (int | Unset):
        from_ (datetime.datetime | None | Unset):
        to (datetime.datetime | None | Unset):
        model (GetConversionJourneysModel | Unset):  Default:
            GetConversionJourneysModel.POSITION_BASED.
        lookback (GetConversionJourneysLookback | Unset):  Default:
            GetConversionJourneysLookback.VALUE_90.
        level (GetConversionJourneysLevel | Unset):  Default: GetConversionJourneysLevel.PLATFORM.
        conversion_kinds (list[GetConversionJourneysConversionKindsItem] | Unset):
        limit (int | Unset):  Default: 50.
        cursor (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | GetConversionJourneysResponse200 | ValidationError]
    """

    kwargs = _get_kwargs(
        workspace=workspace,
        account_id=account_id,
        from_=from_,
        to=to,
        model=model,
        lookback=lookback,
        level=level,
        conversion_kinds=conversion_kinds,
        limit=limit,
        cursor=cursor,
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
    from_: datetime.datetime | None | Unset = UNSET,
    to: datetime.datetime | None | Unset = UNSET,
    model: GetConversionJourneysModel | Unset = GetConversionJourneysModel.POSITION_BASED,
    lookback: GetConversionJourneysLookback | Unset = GetConversionJourneysLookback.VALUE_90,
    level: GetConversionJourneysLevel | Unset = GetConversionJourneysLevel.PLATFORM,
    conversion_kinds: list[GetConversionJourneysConversionKindsItem] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: None | str | Unset = UNSET,
) -> ApiRouteNotFound | ErrorMessage | ErrorMessage | GetConversionJourneysResponse200 | ValidationError | None:
    """Export conversion journeys

     Export the MCP journey read with basis_note and bounded paging. Account selection restricts stored
    claims; earned journeys cover the workspace.

    Args:
        workspace (int):
        account_id (int | Unset):
        from_ (datetime.datetime | None | Unset):
        to (datetime.datetime | None | Unset):
        model (GetConversionJourneysModel | Unset):  Default:
            GetConversionJourneysModel.POSITION_BASED.
        lookback (GetConversionJourneysLookback | Unset):  Default:
            GetConversionJourneysLookback.VALUE_90.
        level (GetConversionJourneysLevel | Unset):  Default: GetConversionJourneysLevel.PLATFORM.
        conversion_kinds (list[GetConversionJourneysConversionKindsItem] | Unset):
        limit (int | Unset):  Default: 50.
        cursor (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiRouteNotFound | ErrorMessage | ErrorMessage | GetConversionJourneysResponse200 | ValidationError
    """

    return sync_detailed(
        workspace=workspace,
        client=client,
        account_id=account_id,
        from_=from_,
        to=to,
        model=model,
        lookback=lookback,
        level=level,
        conversion_kinds=conversion_kinds,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    workspace: int,
    *,
    client: AuthenticatedClient,
    account_id: int | Unset = UNSET,
    from_: datetime.datetime | None | Unset = UNSET,
    to: datetime.datetime | None | Unset = UNSET,
    model: GetConversionJourneysModel | Unset = GetConversionJourneysModel.POSITION_BASED,
    lookback: GetConversionJourneysLookback | Unset = GetConversionJourneysLookback.VALUE_90,
    level: GetConversionJourneysLevel | Unset = GetConversionJourneysLevel.PLATFORM,
    conversion_kinds: list[GetConversionJourneysConversionKindsItem] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: None | str | Unset = UNSET,
) -> Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | GetConversionJourneysResponse200 | ValidationError]:
    """Export conversion journeys

     Export the MCP journey read with basis_note and bounded paging. Account selection restricts stored
    claims; earned journeys cover the workspace.

    Args:
        workspace (int):
        account_id (int | Unset):
        from_ (datetime.datetime | None | Unset):
        to (datetime.datetime | None | Unset):
        model (GetConversionJourneysModel | Unset):  Default:
            GetConversionJourneysModel.POSITION_BASED.
        lookback (GetConversionJourneysLookback | Unset):  Default:
            GetConversionJourneysLookback.VALUE_90.
        level (GetConversionJourneysLevel | Unset):  Default: GetConversionJourneysLevel.PLATFORM.
        conversion_kinds (list[GetConversionJourneysConversionKindsItem] | Unset):
        limit (int | Unset):  Default: 50.
        cursor (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | GetConversionJourneysResponse200 | ValidationError]
    """

    kwargs = _get_kwargs(
        workspace=workspace,
        account_id=account_id,
        from_=from_,
        to=to,
        model=model,
        lookback=lookback,
        level=level,
        conversion_kinds=conversion_kinds,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    workspace: int,
    *,
    client: AuthenticatedClient,
    account_id: int | Unset = UNSET,
    from_: datetime.datetime | None | Unset = UNSET,
    to: datetime.datetime | None | Unset = UNSET,
    model: GetConversionJourneysModel | Unset = GetConversionJourneysModel.POSITION_BASED,
    lookback: GetConversionJourneysLookback | Unset = GetConversionJourneysLookback.VALUE_90,
    level: GetConversionJourneysLevel | Unset = GetConversionJourneysLevel.PLATFORM,
    conversion_kinds: list[GetConversionJourneysConversionKindsItem] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: None | str | Unset = UNSET,
) -> ApiRouteNotFound | ErrorMessage | ErrorMessage | GetConversionJourneysResponse200 | ValidationError | None:
    """Export conversion journeys

     Export the MCP journey read with basis_note and bounded paging. Account selection restricts stored
    claims; earned journeys cover the workspace.

    Args:
        workspace (int):
        account_id (int | Unset):
        from_ (datetime.datetime | None | Unset):
        to (datetime.datetime | None | Unset):
        model (GetConversionJourneysModel | Unset):  Default:
            GetConversionJourneysModel.POSITION_BASED.
        lookback (GetConversionJourneysLookback | Unset):  Default:
            GetConversionJourneysLookback.VALUE_90.
        level (GetConversionJourneysLevel | Unset):  Default: GetConversionJourneysLevel.PLATFORM.
        conversion_kinds (list[GetConversionJourneysConversionKindsItem] | Unset):
        limit (int | Unset):  Default: 50.
        cursor (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiRouteNotFound | ErrorMessage | ErrorMessage | GetConversionJourneysResponse200 | ValidationError
    """

    return (
        await asyncio_detailed(
            workspace=workspace,
            client=client,
            account_id=account_id,
            from_=from_,
            to=to,
            model=model,
            lookback=lookback,
            level=level,
            conversion_kinds=conversion_kinds,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
