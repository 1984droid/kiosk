from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cocusinscert import COCUSINSCERT
from ...types import Response


def _get_kwargs(
    itm_id: int,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/customer_insurance_certificate/{itm_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> COCUSINSCERT | None:
    if response.status_code == 200:
        response_200 = COCUSINSCERT.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[COCUSINSCERT]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    itm_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COCUSINSCERT]:
    """
    Args:
        itm_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COCUSINSCERT]
    """

    kwargs = _get_kwargs(
        itm_id=itm_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    itm_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> COCUSINSCERT | None:
    """
    Args:
        itm_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COCUSINSCERT
    """

    return sync_detailed(
        itm_id=itm_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    itm_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COCUSINSCERT]:
    """
    Args:
        itm_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COCUSINSCERT]
    """

    kwargs = _get_kwargs(
        itm_id=itm_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    itm_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> COCUSINSCERT | None:
    """
    Args:
        itm_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COCUSINSCERT
    """

    return (
        await asyncio_detailed(
            itm_id=itm_id,
            client=client,
        )
    ).parsed
