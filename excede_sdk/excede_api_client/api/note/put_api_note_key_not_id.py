from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.conot import CONOT
from ...types import Response


def _get_kwargs(
    not_id: int,
    *,
    body: CONOT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/note_key/{not_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CONOT | None:
    if response.status_code == 200:
        response_200 = CONOT.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CONOT]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    not_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CONOT,
) -> Response[CONOT]:
    """
    Args:
        not_id (int):
        body (CONOT):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CONOT]
    """

    kwargs = _get_kwargs(
        not_id=not_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    not_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CONOT,
) -> CONOT | None:
    """
    Args:
        not_id (int):
        body (CONOT):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CONOT
    """

    return sync_detailed(
        not_id=not_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    not_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CONOT,
) -> Response[CONOT]:
    """
    Args:
        not_id (int):
        body (CONOT):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CONOT]
    """

    kwargs = _get_kwargs(
        not_id=not_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    not_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: CONOT,
) -> CONOT | None:
    """
    Args:
        not_id (int):
        body (CONOT):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CONOT
    """

    return (
        await asyncio_detailed(
            not_id=not_id,
            client=client,
            body=body,
        )
    ).parsed
