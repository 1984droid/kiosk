from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.acdeptyp import ACDEPTYP
from ...types import Response


def _get_kwargs(
    dep_typ_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/accounting_deposit_type/{dep_typ_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ACDEPTYP | None:
    if response.status_code == 200:
        response_200 = ACDEPTYP.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ACDEPTYP]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dep_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACDEPTYP]:
    """
    Args:
        dep_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACDEPTYP]
    """

    kwargs = _get_kwargs(
        dep_typ_id=dep_typ_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dep_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ACDEPTYP | None:
    """
    Args:
        dep_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACDEPTYP
    """

    return sync_detailed(
        dep_typ_id=dep_typ_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    dep_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACDEPTYP]:
    """
    Args:
        dep_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACDEPTYP]
    """

    kwargs = _get_kwargs(
        dep_typ_id=dep_typ_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dep_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ACDEPTYP | None:
    """
    Args:
        dep_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACDEPTYP
    """

    return (
        await asyncio_detailed(
            dep_typ_id=dep_typ_id,
            client=client,
        )
    ).parsed
