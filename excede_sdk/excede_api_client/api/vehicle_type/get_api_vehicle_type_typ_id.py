from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.vhtyp import VHTYP
from ...types import Response


def _get_kwargs(
    typ_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/vehicle_type/{typ_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> VHTYP | None:
    if response.status_code == 200:
        response_200 = VHTYP.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[VHTYP]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[VHTYP]:
    """
    Args:
        typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VHTYP]
    """

    kwargs = _get_kwargs(
        typ_id=typ_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> VHTYP | None:
    """
    Args:
        typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VHTYP
    """

    return sync_detailed(
        typ_id=typ_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[VHTYP]:
    """
    Args:
        typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VHTYP]
    """

    kwargs = _get_kwargs(
        typ_id=typ_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> VHTYP | None:
    """
    Args:
        typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VHTYP
    """

    return (
        await asyncio_detailed(
            typ_id=typ_id,
            client=client,
        )
    ).parsed
