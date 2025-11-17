from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cover import COVER
from ...types import Response


def _get_kwargs(
    version_name: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/system_version/{version_name}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> COVER | None:
    if response.status_code == 200:
        response_200 = COVER.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[COVER]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    version_name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COVER]:
    """
    Args:
        version_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COVER]
    """

    kwargs = _get_kwargs(
        version_name=version_name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    version_name: str,
    *,
    client: AuthenticatedClient | Client,
) -> COVER | None:
    """
    Args:
        version_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COVER
    """

    return sync_detailed(
        version_name=version_name,
        client=client,
    ).parsed


async def asyncio_detailed(
    version_name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COVER]:
    """
    Args:
        version_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COVER]
    """

    kwargs = _get_kwargs(
        version_name=version_name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    version_name: str,
    *,
    client: AuthenticatedClient | Client,
) -> COVER | None:
    """
    Args:
        version_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COVER
    """

    return (
        await asyncio_detailed(
            version_name=version_name,
            client=client,
        )
    ).parsed
