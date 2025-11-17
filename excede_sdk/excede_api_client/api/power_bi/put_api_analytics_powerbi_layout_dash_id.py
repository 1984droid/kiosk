from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.pspbidash import PSPBIDASH
from ...types import Response


def _get_kwargs(
    dash_id: UUID,
    *,
    body: PSPBIDASH,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/analytics_powerbi/layout/{dash_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PSPBIDASH | None:
    if response.status_code == 200:
        response_200 = PSPBIDASH.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PSPBIDASH]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dash_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PSPBIDASH,
) -> Response[PSPBIDASH]:
    """
    Args:
        dash_id (UUID):
        body (PSPBIDASH):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PSPBIDASH]
    """

    kwargs = _get_kwargs(
        dash_id=dash_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dash_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PSPBIDASH,
) -> PSPBIDASH | None:
    """
    Args:
        dash_id (UUID):
        body (PSPBIDASH):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PSPBIDASH
    """

    return sync_detailed(
        dash_id=dash_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    dash_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PSPBIDASH,
) -> Response[PSPBIDASH]:
    """
    Args:
        dash_id (UUID):
        body (PSPBIDASH):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PSPBIDASH]
    """

    kwargs = _get_kwargs(
        dash_id=dash_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dash_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: PSPBIDASH,
) -> PSPBIDASH | None:
    """
    Args:
        dash_id (UUID):
        body (PSPBIDASH):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PSPBIDASH
    """

    return (
        await asyncio_detailed(
            dash_id=dash_id,
            client=client,
            body=body,
        )
    ).parsed
