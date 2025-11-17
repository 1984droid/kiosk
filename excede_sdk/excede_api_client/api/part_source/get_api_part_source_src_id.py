from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ptsrc import PTSRC
from ...types import Response


def _get_kwargs(
    src_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/part_source/{src_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PTSRC | None:
    if response.status_code == 200:
        response_200 = PTSRC.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PTSRC]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    src_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PTSRC]:
    """
    Args:
        src_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTSRC]
    """

    kwargs = _get_kwargs(
        src_id=src_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    src_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> PTSRC | None:
    """
    Args:
        src_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTSRC
    """

    return sync_detailed(
        src_id=src_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    src_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PTSRC]:
    """
    Args:
        src_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTSRC]
    """

    kwargs = _get_kwargs(
        src_id=src_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    src_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> PTSRC | None:
    """
    Args:
        src_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTSRC
    """

    return (
        await asyncio_detailed(
            src_id=src_id,
            client=client,
        )
    ).parsed
