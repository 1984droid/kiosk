from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ptcla import PTCLA
from ...types import Response


def _get_kwargs(
    cla_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/part_class/{cla_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PTCLA | None:
    if response.status_code == 200:
        response_200 = PTCLA.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PTCLA]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    cla_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PTCLA]:
    """
    Args:
        cla_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTCLA]
    """

    kwargs = _get_kwargs(
        cla_id=cla_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    cla_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> PTCLA | None:
    """
    Args:
        cla_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTCLA
    """

    return sync_detailed(
        cla_id=cla_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    cla_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PTCLA]:
    """
    Args:
        cla_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTCLA]
    """

    kwargs = _get_kwargs(
        cla_id=cla_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    cla_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> PTCLA | None:
    """
    Args:
        cla_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTCLA
    """

    return (
        await asyncio_detailed(
            cla_id=cla_id,
            client=client,
        )
    ).parsed
