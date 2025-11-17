from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ptcod import PTCOD
from ...types import Response


def _get_kwargs(
    cod_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/part_code/{cod_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PTCOD | None:
    if response.status_code == 200:
        response_200 = PTCOD.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PTCOD]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    cod_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PTCOD]:
    """
    Args:
        cod_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTCOD]
    """

    kwargs = _get_kwargs(
        cod_id=cod_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    cod_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> PTCOD | None:
    """
    Args:
        cod_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTCOD
    """

    return sync_detailed(
        cod_id=cod_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    cod_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PTCOD]:
    """
    Args:
        cod_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTCOD]
    """

    kwargs = _get_kwargs(
        cod_id=cod_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    cod_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> PTCOD | None:
    """
    Args:
        cod_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTCOD
    """

    return (
        await asyncio_detailed(
            cod_id=cod_id,
            client=client,
        )
    ).parsed
