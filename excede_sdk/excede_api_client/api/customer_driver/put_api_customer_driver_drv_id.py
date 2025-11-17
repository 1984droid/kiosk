from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cocusdrv import COCUSDRV
from ...types import Response


def _get_kwargs(
    drv_id: str,
    *,
    body: COCUSDRV,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/customer_driver/{drv_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> COCUSDRV | None:
    if response.status_code == 200:
        response_200 = COCUSDRV.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[COCUSDRV]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    drv_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COCUSDRV,
) -> Response[COCUSDRV]:
    """
    Args:
        drv_id (str):
        body (COCUSDRV):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COCUSDRV]
    """

    kwargs = _get_kwargs(
        drv_id=drv_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    drv_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COCUSDRV,
) -> COCUSDRV | None:
    """
    Args:
        drv_id (str):
        body (COCUSDRV):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COCUSDRV
    """

    return sync_detailed(
        drv_id=drv_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    drv_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COCUSDRV,
) -> Response[COCUSDRV]:
    """
    Args:
        drv_id (str):
        body (COCUSDRV):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COCUSDRV]
    """

    kwargs = _get_kwargs(
        drv_id=drv_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    drv_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COCUSDRV,
) -> COCUSDRV | None:
    """
    Args:
        drv_id (str):
        body (COCUSDRV):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COCUSDRV
    """

    return (
        await asyncio_detailed(
            drv_id=drv_id,
            client=client,
            body=body,
        )
    ).parsed
