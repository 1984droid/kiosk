from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.acbnk import ACBNK
from ...types import Response


def _get_kwargs(
    bnk_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/accounting_bank/{bnk_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ACBNK | None:
    if response.status_code == 200:
        response_200 = ACBNK.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ACBNK]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    bnk_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACBNK]:
    """
    Args:
        bnk_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACBNK]
    """

    kwargs = _get_kwargs(
        bnk_id=bnk_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    bnk_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ACBNK | None:
    """
    Args:
        bnk_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACBNK
    """

    return sync_detailed(
        bnk_id=bnk_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    bnk_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACBNK]:
    """
    Args:
        bnk_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACBNK]
    """

    kwargs = _get_kwargs(
        bnk_id=bnk_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    bnk_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ACBNK | None:
    """
    Args:
        bnk_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACBNK
    """

    return (
        await asyncio_detailed(
            bnk_id=bnk_id,
            client=client,
        )
    ).parsed
