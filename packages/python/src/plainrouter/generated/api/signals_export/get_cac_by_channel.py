import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_route_not_found import ApiRouteNotFound
from ...models.error_message import ErrorMessage
from ...models.get_cac_by_channel_conversion_kind import GetCacByChannelConversionKind
from ...models.get_cac_by_channel_level import GetCacByChannelLevel
from ...models.get_cac_by_channel_lookback import GetCacByChannelLookback
from ...models.get_cac_by_channel_model import GetCacByChannelModel
from ...models.get_cac_by_channel_response_200 import GetCacByChannelResponse200
from ...models.validation_error import ValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    workspace: int,
    *,
    account_id: int | Unset = UNSET,
    from_: datetime.datetime | None | Unset = UNSET,
    to: datetime.datetime | None | Unset = UNSET,
    model: GetCacByChannelModel | Unset = GetCacByChannelModel.POSITION_BASED,
    lookback: GetCacByChannelLookback | Unset = GetCacByChannelLookback.VALUE_90,
    level: GetCacByChannelLevel | Unset = GetCacByChannelLevel.PLATFORM,
    conversion_kind: GetCacByChannelConversionKind | Unset = GetCacByChannelConversionKind.SUBSCRIBED,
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

    json_conversion_kind: str | Unset = UNSET
    if not isinstance(conversion_kind, Unset):
        json_conversion_kind = conversion_kind.value

    params["conversion_kind"] = json_conversion_kind

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/workspaces/{workspace}/admin/cac-by-channel".format(
            workspace=quote(str(workspace), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiRouteNotFound | ErrorMessage | ErrorMessage | GetCacByChannelResponse200 | ValidationError | None:
    if response.status_code == 200:
        response_200 = GetCacByChannelResponse200.from_dict(response.json())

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
) -> Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | GetCacByChannelResponse200 | ValidationError]:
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
    model: GetCacByChannelModel | Unset = GetCacByChannelModel.POSITION_BASED,
    lookback: GetCacByChannelLookback | Unset = GetCacByChannelLookback.VALUE_90,
    level: GetCacByChannelLevel | Unset = GetCacByChannelLevel.PLATFORM,
    conversion_kind: GetCacByChannelConversionKind | Unset = GetCacByChannelConversionKind.SUBSCRIBED,
) -> Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | GetCacByChannelResponse200 | ValidationError]:
    """Export cost per earned conversion by channel

     Export the MCP CAC read with basis_note and stored spend. Account selection restricts claims and
    spend; earned counts cover the workspace.

    Args:
        workspace (int):
        account_id (int | Unset):
        from_ (datetime.datetime | None | Unset):
        to (datetime.datetime | None | Unset):
        model (GetCacByChannelModel | Unset):  Default: GetCacByChannelModel.POSITION_BASED.
        lookback (GetCacByChannelLookback | Unset):  Default: GetCacByChannelLookback.VALUE_90.
        level (GetCacByChannelLevel | Unset):  Default: GetCacByChannelLevel.PLATFORM.
        conversion_kind (GetCacByChannelConversionKind | Unset):  Default:
            GetCacByChannelConversionKind.SUBSCRIBED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | GetCacByChannelResponse200 | ValidationError]
    """

    kwargs = _get_kwargs(
        workspace=workspace,
        account_id=account_id,
        from_=from_,
        to=to,
        model=model,
        lookback=lookback,
        level=level,
        conversion_kind=conversion_kind,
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
    model: GetCacByChannelModel | Unset = GetCacByChannelModel.POSITION_BASED,
    lookback: GetCacByChannelLookback | Unset = GetCacByChannelLookback.VALUE_90,
    level: GetCacByChannelLevel | Unset = GetCacByChannelLevel.PLATFORM,
    conversion_kind: GetCacByChannelConversionKind | Unset = GetCacByChannelConversionKind.SUBSCRIBED,
) -> ApiRouteNotFound | ErrorMessage | ErrorMessage | GetCacByChannelResponse200 | ValidationError | None:
    """Export cost per earned conversion by channel

     Export the MCP CAC read with basis_note and stored spend. Account selection restricts claims and
    spend; earned counts cover the workspace.

    Args:
        workspace (int):
        account_id (int | Unset):
        from_ (datetime.datetime | None | Unset):
        to (datetime.datetime | None | Unset):
        model (GetCacByChannelModel | Unset):  Default: GetCacByChannelModel.POSITION_BASED.
        lookback (GetCacByChannelLookback | Unset):  Default: GetCacByChannelLookback.VALUE_90.
        level (GetCacByChannelLevel | Unset):  Default: GetCacByChannelLevel.PLATFORM.
        conversion_kind (GetCacByChannelConversionKind | Unset):  Default:
            GetCacByChannelConversionKind.SUBSCRIBED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiRouteNotFound | ErrorMessage | ErrorMessage | GetCacByChannelResponse200 | ValidationError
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
        conversion_kind=conversion_kind,
    ).parsed


async def asyncio_detailed(
    workspace: int,
    *,
    client: AuthenticatedClient,
    account_id: int | Unset = UNSET,
    from_: datetime.datetime | None | Unset = UNSET,
    to: datetime.datetime | None | Unset = UNSET,
    model: GetCacByChannelModel | Unset = GetCacByChannelModel.POSITION_BASED,
    lookback: GetCacByChannelLookback | Unset = GetCacByChannelLookback.VALUE_90,
    level: GetCacByChannelLevel | Unset = GetCacByChannelLevel.PLATFORM,
    conversion_kind: GetCacByChannelConversionKind | Unset = GetCacByChannelConversionKind.SUBSCRIBED,
) -> Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | GetCacByChannelResponse200 | ValidationError]:
    """Export cost per earned conversion by channel

     Export the MCP CAC read with basis_note and stored spend. Account selection restricts claims and
    spend; earned counts cover the workspace.

    Args:
        workspace (int):
        account_id (int | Unset):
        from_ (datetime.datetime | None | Unset):
        to (datetime.datetime | None | Unset):
        model (GetCacByChannelModel | Unset):  Default: GetCacByChannelModel.POSITION_BASED.
        lookback (GetCacByChannelLookback | Unset):  Default: GetCacByChannelLookback.VALUE_90.
        level (GetCacByChannelLevel | Unset):  Default: GetCacByChannelLevel.PLATFORM.
        conversion_kind (GetCacByChannelConversionKind | Unset):  Default:
            GetCacByChannelConversionKind.SUBSCRIBED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiRouteNotFound | ErrorMessage | ErrorMessage | GetCacByChannelResponse200 | ValidationError]
    """

    kwargs = _get_kwargs(
        workspace=workspace,
        account_id=account_id,
        from_=from_,
        to=to,
        model=model,
        lookback=lookback,
        level=level,
        conversion_kind=conversion_kind,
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
    model: GetCacByChannelModel | Unset = GetCacByChannelModel.POSITION_BASED,
    lookback: GetCacByChannelLookback | Unset = GetCacByChannelLookback.VALUE_90,
    level: GetCacByChannelLevel | Unset = GetCacByChannelLevel.PLATFORM,
    conversion_kind: GetCacByChannelConversionKind | Unset = GetCacByChannelConversionKind.SUBSCRIBED,
) -> ApiRouteNotFound | ErrorMessage | ErrorMessage | GetCacByChannelResponse200 | ValidationError | None:
    """Export cost per earned conversion by channel

     Export the MCP CAC read with basis_note and stored spend. Account selection restricts claims and
    spend; earned counts cover the workspace.

    Args:
        workspace (int):
        account_id (int | Unset):
        from_ (datetime.datetime | None | Unset):
        to (datetime.datetime | None | Unset):
        model (GetCacByChannelModel | Unset):  Default: GetCacByChannelModel.POSITION_BASED.
        lookback (GetCacByChannelLookback | Unset):  Default: GetCacByChannelLookback.VALUE_90.
        level (GetCacByChannelLevel | Unset):  Default: GetCacByChannelLevel.PLATFORM.
        conversion_kind (GetCacByChannelConversionKind | Unset):  Default:
            GetCacByChannelConversionKind.SUBSCRIBED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiRouteNotFound | ErrorMessage | ErrorMessage | GetCacByChannelResponse200 | ValidationError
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
            conversion_kind=conversion_kind,
        )
    ).parsed
