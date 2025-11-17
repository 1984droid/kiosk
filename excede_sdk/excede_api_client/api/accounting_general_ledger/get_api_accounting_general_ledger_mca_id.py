from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.acmca import ACMCA
from ...types import Response


def _get_kwargs(
    mca_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/accounting_general_ledger/{mca_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ACMCA | None:
    if response.status_code == 200:
        response_200 = ACMCA.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ACMCA]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    mca_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACMCA]:
    """
    Args:
        mca_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACMCA]
    """

    kwargs = _get_kwargs(
        mca_id=mca_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    mca_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ACMCA | None:
    """
    Args:
        mca_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACMCA
    """

    return sync_detailed(
        mca_id=mca_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    mca_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACMCA]:
    """
    Args:
        mca_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACMCA]
    """

    kwargs = _get_kwargs(
        mca_id=mca_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    mca_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ACMCA | None:
    """
    Args:
        mca_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACMCA
    """

    return (
        await asyncio_detailed(
            mca_id=mca_id,
            client=client,
        )
    ).parsed
