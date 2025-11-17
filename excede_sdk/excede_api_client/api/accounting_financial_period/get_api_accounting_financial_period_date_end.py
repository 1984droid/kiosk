import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.acfyrprd import ACFYRPRD
from ...types import Response


def _get_kwargs(
    date_end: datetime.datetime,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/accounting_financial_period/{date_end}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ACFYRPRD | None:
    if response.status_code == 200:
        response_200 = ACFYRPRD.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ACFYRPRD]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    date_end: datetime.datetime,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACFYRPRD]:
    """
    Args:
        date_end (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACFYRPRD]
    """

    kwargs = _get_kwargs(
        date_end=date_end,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    date_end: datetime.datetime,
    *,
    client: AuthenticatedClient | Client,
) -> ACFYRPRD | None:
    """
    Args:
        date_end (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACFYRPRD
    """

    return sync_detailed(
        date_end=date_end,
        client=client,
    ).parsed


async def asyncio_detailed(
    date_end: datetime.datetime,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACFYRPRD]:
    """
    Args:
        date_end (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACFYRPRD]
    """

    kwargs = _get_kwargs(
        date_end=date_end,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    date_end: datetime.datetime,
    *,
    client: AuthenticatedClient | Client,
) -> ACFYRPRD | None:
    """
    Args:
        date_end (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACFYRPRD
    """

    return (
        await asyncio_detailed(
            date_end=date_end,
            client=client,
        )
    ).parsed
