from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cowsp import COWSP
from ...types import Response


def _get_kwargs(
    wsp_id: int,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/company_workspace/{wsp_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> COWSP | None:
    if response.status_code == 200:
        response_200 = COWSP.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[COWSP]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    wsp_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COWSP]:
    """
    Args:
        wsp_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COWSP]
    """

    kwargs = _get_kwargs(
        wsp_id=wsp_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    wsp_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> COWSP | None:
    """
    Args:
        wsp_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COWSP
    """

    return sync_detailed(
        wsp_id=wsp_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    wsp_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COWSP]:
    """
    Args:
        wsp_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COWSP]
    """

    kwargs = _get_kwargs(
        wsp_id=wsp_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    wsp_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> COWSP | None:
    """
    Args:
        wsp_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COWSP
    """

    return (
        await asyncio_detailed(
            wsp_id=wsp_id,
            client=client,
        )
    ).parsed
