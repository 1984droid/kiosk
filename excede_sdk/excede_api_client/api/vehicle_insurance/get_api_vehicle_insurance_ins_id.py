from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.vhins import VHINS
from ...types import Response


def _get_kwargs(
    ins_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/vehicle_insurance/{ins_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> VHINS | None:
    if response.status_code == 200:
        response_200 = VHINS.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[VHINS]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ins_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[VHINS]:
    """
    Args:
        ins_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VHINS]
    """

    kwargs = _get_kwargs(
        ins_id=ins_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ins_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> VHINS | None:
    """
    Args:
        ins_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VHINS
    """

    return sync_detailed(
        ins_id=ins_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    ins_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[VHINS]:
    """
    Args:
        ins_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VHINS]
    """

    kwargs = _get_kwargs(
        ins_id=ins_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ins_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> VHINS | None:
    """
    Args:
        ins_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VHINS
    """

    return (
        await asyncio_detailed(
            ins_id=ins_id,
            client=client,
        )
    ).parsed
