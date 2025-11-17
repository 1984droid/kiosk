from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.pttrfsls import PTTRFSLS
from ...types import Response


def _get_kwargs(
    itm_id: int,
    origin: int,
    offset_itm_id: int,
    *,
    body: PTTRFSLS,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/part_transfer_sale_link/{itm_id}/{origin}/{offset_itm_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PTTRFSLS | None:
    if response.status_code == 200:
        response_200 = PTTRFSLS.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PTTRFSLS]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    itm_id: int,
    origin: int,
    offset_itm_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: PTTRFSLS,
) -> Response[PTTRFSLS]:
    """
    Args:
        itm_id (int):
        origin (int):
        offset_itm_id (int):
        body (PTTRFSLS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTTRFSLS]
    """

    kwargs = _get_kwargs(
        itm_id=itm_id,
        origin=origin,
        offset_itm_id=offset_itm_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    itm_id: int,
    origin: int,
    offset_itm_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: PTTRFSLS,
) -> PTTRFSLS | None:
    """
    Args:
        itm_id (int):
        origin (int):
        offset_itm_id (int):
        body (PTTRFSLS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTTRFSLS
    """

    return sync_detailed(
        itm_id=itm_id,
        origin=origin,
        offset_itm_id=offset_itm_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    itm_id: int,
    origin: int,
    offset_itm_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: PTTRFSLS,
) -> Response[PTTRFSLS]:
    """
    Args:
        itm_id (int):
        origin (int):
        offset_itm_id (int):
        body (PTTRFSLS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTTRFSLS]
    """

    kwargs = _get_kwargs(
        itm_id=itm_id,
        origin=origin,
        offset_itm_id=offset_itm_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    itm_id: int,
    origin: int,
    offset_itm_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: PTTRFSLS,
) -> PTTRFSLS | None:
    """
    Args:
        itm_id (int):
        origin (int):
        offset_itm_id (int):
        body (PTTRFSLS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTTRFSLS
    """

    return (
        await asyncio_detailed(
            itm_id=itm_id,
            origin=origin,
            offset_itm_id=offset_itm_id,
            client=client,
            body=body,
        )
    ).parsed
