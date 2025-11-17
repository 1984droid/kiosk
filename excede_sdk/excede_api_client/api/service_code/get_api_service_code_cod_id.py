from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.svcod import SVCOD
from ...types import Response


def _get_kwargs(
    cod_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/service_code/{cod_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> SVCOD | None:
    if response.status_code == 200:
        response_200 = SVCOD.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[SVCOD]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    cod_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[SVCOD]:
    """
    Args:
        cod_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SVCOD]
    """

    kwargs = _get_kwargs(
        cod_id=cod_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    cod_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> SVCOD | None:
    """
    Args:
        cod_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SVCOD
    """

    return sync_detailed(
        cod_id=cod_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    cod_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[SVCOD]:
    """
    Args:
        cod_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SVCOD]
    """

    kwargs = _get_kwargs(
        cod_id=cod_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    cod_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> SVCOD | None:
    """
    Args:
        cod_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SVCOD
    """

    return (
        await asyncio_detailed(
            cod_id=cod_id,
            client=client,
        )
    ).parsed
