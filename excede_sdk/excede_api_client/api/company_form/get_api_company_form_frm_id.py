from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cofrm import COFRM
from ...types import Response


def _get_kwargs(
    frm_id: int,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/company_form/{frm_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> COFRM | None:
    if response.status_code == 200:
        response_200 = COFRM.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[COFRM]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    frm_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COFRM]:
    """
    Args:
        frm_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COFRM]
    """

    kwargs = _get_kwargs(
        frm_id=frm_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    frm_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> COFRM | None:
    """
    Args:
        frm_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COFRM
    """

    return sync_detailed(
        frm_id=frm_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    frm_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COFRM]:
    """
    Args:
        frm_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COFRM]
    """

    kwargs = _get_kwargs(
        frm_id=frm_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    frm_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> COFRM | None:
    """
    Args:
        frm_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COFRM
    """

    return (
        await asyncio_detailed(
            frm_id=frm_id,
            client=client,
        )
    ).parsed
