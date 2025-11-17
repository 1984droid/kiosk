from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ptexp import PTEXP
from ...types import Response


def _get_kwargs(
    itm_id: int,
    origin: int,
    *,
    body: PTEXP,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/part_exception/{itm_id}/{origin}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PTEXP | None:
    if response.status_code == 200:
        response_200 = PTEXP.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PTEXP]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    itm_id: int,
    origin: int,
    *,
    client: AuthenticatedClient | Client,
    body: PTEXP,
) -> Response[PTEXP]:
    """
    Args:
        itm_id (int):
        origin (int):
        body (PTEXP):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTEXP]
    """

    kwargs = _get_kwargs(
        itm_id=itm_id,
        origin=origin,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    itm_id: int,
    origin: int,
    *,
    client: AuthenticatedClient | Client,
    body: PTEXP,
) -> PTEXP | None:
    """
    Args:
        itm_id (int):
        origin (int):
        body (PTEXP):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTEXP
    """

    return sync_detailed(
        itm_id=itm_id,
        origin=origin,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    itm_id: int,
    origin: int,
    *,
    client: AuthenticatedClient | Client,
    body: PTEXP,
) -> Response[PTEXP]:
    """
    Args:
        itm_id (int):
        origin (int):
        body (PTEXP):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTEXP]
    """

    kwargs = _get_kwargs(
        itm_id=itm_id,
        origin=origin,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    itm_id: int,
    origin: int,
    *,
    client: AuthenticatedClient | Client,
    body: PTEXP,
) -> PTEXP | None:
    """
    Args:
        itm_id (int):
        origin (int):
        body (PTEXP):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTEXP
    """

    return (
        await asyncio_detailed(
            itm_id=itm_id,
            origin=origin,
            client=client,
            body=body,
        )
    ).parsed
