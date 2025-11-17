from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.vhipo import VHIPO
from ...types import Response


def _get_kwargs(
    ipo_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/addon_back_product/{ipo_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> VHIPO | None:
    if response.status_code == 200:
        response_200 = VHIPO.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[VHIPO]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ipo_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[VHIPO]:
    """
    Args:
        ipo_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VHIPO]
    """

    kwargs = _get_kwargs(
        ipo_id=ipo_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ipo_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> VHIPO | None:
    """
    Args:
        ipo_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VHIPO
    """

    return sync_detailed(
        ipo_id=ipo_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    ipo_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[VHIPO]:
    """
    Args:
        ipo_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VHIPO]
    """

    kwargs = _get_kwargs(
        ipo_id=ipo_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ipo_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> VHIPO | None:
    """
    Args:
        ipo_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VHIPO
    """

    return (
        await asyncio_detailed(
            ipo_id=ipo_id,
            client=client,
        )
    ).parsed
