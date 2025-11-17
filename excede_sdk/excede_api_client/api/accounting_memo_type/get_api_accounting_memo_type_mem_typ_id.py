from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.acmemtyp import ACMEMTYP
from ...types import Response


def _get_kwargs(
    mem_typ_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/accounting_memo_type/{mem_typ_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ACMEMTYP | None:
    if response.status_code == 200:
        response_200 = ACMEMTYP.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ACMEMTYP]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    mem_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACMEMTYP]:
    """
    Args:
        mem_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACMEMTYP]
    """

    kwargs = _get_kwargs(
        mem_typ_id=mem_typ_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    mem_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ACMEMTYP | None:
    """
    Args:
        mem_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACMEMTYP
    """

    return sync_detailed(
        mem_typ_id=mem_typ_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    mem_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACMEMTYP]:
    """
    Args:
        mem_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACMEMTYP]
    """

    kwargs = _get_kwargs(
        mem_typ_id=mem_typ_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    mem_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ACMEMTYP | None:
    """
    Args:
        mem_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACMEMTYP
    """

    return (
        await asyncio_detailed(
            mem_typ_id=mem_typ_id,
            client=client,
        )
    ).parsed
