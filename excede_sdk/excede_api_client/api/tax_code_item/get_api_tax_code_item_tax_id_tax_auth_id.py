from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cotaxitm import COTAXITM
from ...types import Response


def _get_kwargs(
    tax_id: str,
    tax_auth_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/tax_code_item/{tax_id}/{tax_auth_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> COTAXITM | None:
    if response.status_code == 200:
        response_200 = COTAXITM.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[COTAXITM]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    tax_id: str,
    tax_auth_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COTAXITM]:
    """
    Args:
        tax_id (str):
        tax_auth_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COTAXITM]
    """

    kwargs = _get_kwargs(
        tax_id=tax_id,
        tax_auth_id=tax_auth_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tax_id: str,
    tax_auth_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> COTAXITM | None:
    """
    Args:
        tax_id (str):
        tax_auth_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COTAXITM
    """

    return sync_detailed(
        tax_id=tax_id,
        tax_auth_id=tax_auth_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    tax_id: str,
    tax_auth_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COTAXITM]:
    """
    Args:
        tax_id (str):
        tax_auth_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COTAXITM]
    """

    kwargs = _get_kwargs(
        tax_id=tax_id,
        tax_auth_id=tax_auth_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tax_id: str,
    tax_auth_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> COTAXITM | None:
    """
    Args:
        tax_id (str):
        tax_auth_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COTAXITM
    """

    return (
        await asyncio_detailed(
            tax_id=tax_id,
            tax_auth_id=tax_auth_id,
            client=client,
        )
    ).parsed
