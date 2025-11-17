from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.acje import ACJE
from ...types import Response


def _get_kwargs(
    je_id: int,
    *,
    body: ACJE,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/accounting_journal_entry/{je_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ACJE | None:
    if response.status_code == 200:
        response_200 = ACJE.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ACJE]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    je_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ACJE,
) -> Response[ACJE]:
    """
    Args:
        je_id (int):
        body (ACJE):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACJE]
    """

    kwargs = _get_kwargs(
        je_id=je_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    je_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ACJE,
) -> ACJE | None:
    """
    Args:
        je_id (int):
        body (ACJE):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACJE
    """

    return sync_detailed(
        je_id=je_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    je_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ACJE,
) -> Response[ACJE]:
    """
    Args:
        je_id (int):
        body (ACJE):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACJE]
    """

    kwargs = _get_kwargs(
        je_id=je_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    je_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ACJE,
) -> ACJE | None:
    """
    Args:
        je_id (int):
        body (ACJE):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACJE
    """

    return (
        await asyncio_detailed(
            je_id=je_id,
            client=client,
            body=body,
        )
    ).parsed
