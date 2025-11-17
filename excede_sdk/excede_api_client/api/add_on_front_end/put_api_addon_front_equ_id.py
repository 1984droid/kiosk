from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.vhequ import VHEQU
from ...types import Response


def _get_kwargs(
    equ_id: str,
    *,
    body: VHEQU,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/addon_front/{equ_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> VHEQU | None:
    if response.status_code == 200:
        response_200 = VHEQU.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[VHEQU]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    equ_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: VHEQU,
) -> Response[VHEQU]:
    """
    Args:
        equ_id (str):
        body (VHEQU):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VHEQU]
    """

    kwargs = _get_kwargs(
        equ_id=equ_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    equ_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: VHEQU,
) -> VHEQU | None:
    """
    Args:
        equ_id (str):
        body (VHEQU):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VHEQU
    """

    return sync_detailed(
        equ_id=equ_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    equ_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: VHEQU,
) -> Response[VHEQU]:
    """
    Args:
        equ_id (str):
        body (VHEQU):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VHEQU]
    """

    kwargs = _get_kwargs(
        equ_id=equ_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    equ_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: VHEQU,
) -> VHEQU | None:
    """
    Args:
        equ_id (str):
        body (VHEQU):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VHEQU
    """

    return (
        await asyncio_detailed(
            equ_id=equ_id,
            client=client,
            body=body,
        )
    ).parsed
