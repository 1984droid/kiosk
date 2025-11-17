from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.acdep import ACDEP
from ...types import Response


def _get_kwargs(
    dep_id: str,
    *,
    body: ACDEP,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/accounting_deposit/{dep_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ACDEP | None:
    if response.status_code == 200:
        response_200 = ACDEP.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ACDEP]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dep_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ACDEP,
) -> Response[ACDEP]:
    """
    Args:
        dep_id (str):
        body (ACDEP):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACDEP]
    """

    kwargs = _get_kwargs(
        dep_id=dep_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dep_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ACDEP,
) -> ACDEP | None:
    """
    Args:
        dep_id (str):
        body (ACDEP):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACDEP
    """

    return sync_detailed(
        dep_id=dep_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    dep_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ACDEP,
) -> Response[ACDEP]:
    """
    Args:
        dep_id (str):
        body (ACDEP):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACDEP]
    """

    kwargs = _get_kwargs(
        dep_id=dep_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dep_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ACDEP,
) -> ACDEP | None:
    """
    Args:
        dep_id (str):
        body (ACDEP):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACDEP
    """

    return (
        await asyncio_detailed(
            dep_id=dep_id,
            client=client,
            body=body,
        )
    ).parsed
