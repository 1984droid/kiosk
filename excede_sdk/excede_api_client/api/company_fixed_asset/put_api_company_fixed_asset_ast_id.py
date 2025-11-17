from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.coast import COAST
from ...types import Response


def _get_kwargs(
    ast_id: str,
    *,
    body: COAST,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/company_fixed_asset/{ast_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> COAST | None:
    if response.status_code == 200:
        response_200 = COAST.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[COAST]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ast_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COAST,
) -> Response[COAST]:
    """
    Args:
        ast_id (str):
        body (COAST):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COAST]
    """

    kwargs = _get_kwargs(
        ast_id=ast_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ast_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COAST,
) -> COAST | None:
    """
    Args:
        ast_id (str):
        body (COAST):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COAST
    """

    return sync_detailed(
        ast_id=ast_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ast_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COAST,
) -> Response[COAST]:
    """
    Args:
        ast_id (str):
        body (COAST):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COAST]
    """

    kwargs = _get_kwargs(
        ast_id=ast_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ast_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COAST,
) -> COAST | None:
    """
    Args:
        ast_id (str):
        body (COAST):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COAST
    """

    return (
        await asyncio_detailed(
            ast_id=ast_id,
            client=client,
            body=body,
        )
    ).parsed
