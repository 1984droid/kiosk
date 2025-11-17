from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.coven import COVEN
from ...types import Response


def _get_kwargs(
    ven_id: str,
    *,
    body: COVEN,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/vendor/{ven_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> COVEN | None:
    if response.status_code == 200:
        response_200 = COVEN.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[COVEN]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ven_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COVEN,
) -> Response[COVEN]:
    """
    Args:
        ven_id (str):
        body (COVEN):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COVEN]
    """

    kwargs = _get_kwargs(
        ven_id=ven_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ven_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COVEN,
) -> COVEN | None:
    """
    Args:
        ven_id (str):
        body (COVEN):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COVEN
    """

    return sync_detailed(
        ven_id=ven_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ven_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COVEN,
) -> Response[COVEN]:
    """
    Args:
        ven_id (str):
        body (COVEN):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COVEN]
    """

    kwargs = _get_kwargs(
        ven_id=ven_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ven_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COVEN,
) -> COVEN | None:
    """
    Args:
        ven_id (str):
        body (COVEN):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COVEN
    """

    return (
        await asyncio_detailed(
            ven_id=ven_id,
            client=client,
            body=body,
        )
    ).parsed
