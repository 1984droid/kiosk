import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.acmcaprd import ACMCAPRD
from ...types import Response


def _get_kwargs(
    mca_id: str,
    date_end: datetime.datetime,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/accounting_general_ledger_period/{mca_id}/{date_end}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ACMCAPRD | None:
    if response.status_code == 200:
        response_200 = ACMCAPRD.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ACMCAPRD]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    mca_id: str,
    date_end: datetime.datetime,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACMCAPRD]:
    """
    Args:
        mca_id (str):
        date_end (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACMCAPRD]
    """

    kwargs = _get_kwargs(
        mca_id=mca_id,
        date_end=date_end,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    mca_id: str,
    date_end: datetime.datetime,
    *,
    client: AuthenticatedClient | Client,
) -> ACMCAPRD | None:
    """
    Args:
        mca_id (str):
        date_end (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACMCAPRD
    """

    return sync_detailed(
        mca_id=mca_id,
        date_end=date_end,
        client=client,
    ).parsed


async def asyncio_detailed(
    mca_id: str,
    date_end: datetime.datetime,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACMCAPRD]:
    """
    Args:
        mca_id (str):
        date_end (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACMCAPRD]
    """

    kwargs = _get_kwargs(
        mca_id=mca_id,
        date_end=date_end,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    mca_id: str,
    date_end: datetime.datetime,
    *,
    client: AuthenticatedClient | Client,
) -> ACMCAPRD | None:
    """
    Args:
        mca_id (str):
        date_end (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACMCAPRD
    """

    return (
        await asyncio_detailed(
            mca_id=mca_id,
            date_end=date_end,
            client=client,
        )
    ).parsed
