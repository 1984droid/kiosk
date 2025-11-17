from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.pttap import PTTAP
from ...types import Response


def _get_kwargs(
    ven_prt_id: str,
    src_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/part_tape/{ven_prt_id}/{src_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PTTAP | None:
    if response.status_code == 200:
        response_200 = PTTAP.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PTTAP]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ven_prt_id: str,
    src_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PTTAP]:
    """
    Args:
        ven_prt_id (str):
        src_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTTAP]
    """

    kwargs = _get_kwargs(
        ven_prt_id=ven_prt_id,
        src_id=src_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ven_prt_id: str,
    src_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> PTTAP | None:
    """
    Args:
        ven_prt_id (str):
        src_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTTAP
    """

    return sync_detailed(
        ven_prt_id=ven_prt_id,
        src_id=src_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    ven_prt_id: str,
    src_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PTTAP]:
    """
    Args:
        ven_prt_id (str):
        src_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTTAP]
    """

    kwargs = _get_kwargs(
        ven_prt_id=ven_prt_id,
        src_id=src_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ven_prt_id: str,
    src_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> PTTAP | None:
    """
    Args:
        ven_prt_id (str):
        src_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTTAP
    """

    return (
        await asyncio_detailed(
            ven_prt_id=ven_prt_id,
            src_id=src_id,
            client=client,
        )
    ).parsed
