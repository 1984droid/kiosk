from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.acdsb import ACDSB
from ...types import Response


def _get_kwargs(
    dsb_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/accounting_disbursement/{dsb_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ACDSB | None:
    if response.status_code == 200:
        response_200 = ACDSB.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ACDSB]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dsb_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACDSB]:
    """
    Args:
        dsb_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACDSB]
    """

    kwargs = _get_kwargs(
        dsb_id=dsb_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dsb_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ACDSB | None:
    """
    Args:
        dsb_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACDSB
    """

    return sync_detailed(
        dsb_id=dsb_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    dsb_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACDSB]:
    """
    Args:
        dsb_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACDSB]
    """

    kwargs = _get_kwargs(
        dsb_id=dsb_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dsb_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ACDSB | None:
    """
    Args:
        dsb_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACDSB
    """

    return (
        await asyncio_detailed(
            dsb_id=dsb_id,
            client=client,
        )
    ).parsed
