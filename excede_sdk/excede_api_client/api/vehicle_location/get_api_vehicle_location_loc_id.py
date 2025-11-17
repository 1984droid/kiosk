from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.vhloc import VHLOC
from ...types import Response


def _get_kwargs(
    loc_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/vehicle_location/{loc_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> VHLOC | None:
    if response.status_code == 200:
        response_200 = VHLOC.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[VHLOC]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    loc_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[VHLOC]:
    """
    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VHLOC]
    """

    kwargs = _get_kwargs(
        loc_id=loc_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    loc_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> VHLOC | None:
    """
    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VHLOC
    """

    return sync_detailed(
        loc_id=loc_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    loc_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[VHLOC]:
    """
    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VHLOC]
    """

    kwargs = _get_kwargs(
        loc_id=loc_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    loc_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> VHLOC | None:
    """
    Args:
        loc_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VHLOC
    """

    return (
        await asyncio_detailed(
            loc_id=loc_id,
            client=client,
        )
    ).parsed
