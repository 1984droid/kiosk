from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ptsls import PTSLS
from ...types import Response


def _get_kwargs(
    cus_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/default/part_order/{cus_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PTSLS | None:
    if response.status_code == 200:
        response_200 = PTSLS.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PTSLS]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    cus_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PTSLS]:
    """Returns any default information needed for a Part Order

    Args:
        cus_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTSLS]
    """

    kwargs = _get_kwargs(
        cus_id=cus_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    cus_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> PTSLS | None:
    """Returns any default information needed for a Part Order

    Args:
        cus_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTSLS
    """

    return sync_detailed(
        cus_id=cus_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    cus_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PTSLS]:
    """Returns any default information needed for a Part Order

    Args:
        cus_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTSLS]
    """

    kwargs = _get_kwargs(
        cus_id=cus_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    cus_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> PTSLS | None:
    """Returns any default information needed for a Part Order

    Args:
        cus_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTSLS
    """

    return (
        await asyncio_detailed(
            cus_id=cus_id,
            client=client,
        )
    ).parsed
