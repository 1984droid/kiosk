from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.colog import COLOG
from ...types import Response


def _get_kwargs(
    log_id: int,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/change_log/{log_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> COLOG | None:
    if response.status_code == 200:
        response_200 = COLOG.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[COLOG]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    log_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COLOG]:
    """
    Args:
        log_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COLOG]
    """

    kwargs = _get_kwargs(
        log_id=log_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    log_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> COLOG | None:
    """
    Args:
        log_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COLOG
    """

    return sync_detailed(
        log_id=log_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    log_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COLOG]:
    """
    Args:
        log_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COLOG]
    """

    kwargs = _get_kwargs(
        log_id=log_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    log_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> COLOG | None:
    """
    Args:
        log_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COLOG
    """

    return (
        await asyncio_detailed(
            log_id=log_id,
            client=client,
        )
    ).parsed
