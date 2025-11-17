from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cozip import COZIP
from ...types import Response


def _get_kwargs(
    post: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/postal_code/{post}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> COZIP | None:
    if response.status_code == 200:
        response_200 = COZIP.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[COZIP]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    post: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COZIP]:
    """
    Args:
        post (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COZIP]
    """

    kwargs = _get_kwargs(
        post=post,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    post: str,
    *,
    client: AuthenticatedClient | Client,
) -> COZIP | None:
    """
    Args:
        post (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COZIP
    """

    return sync_detailed(
        post=post,
        client=client,
    ).parsed


async def asyncio_detailed(
    post: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COZIP]:
    """
    Args:
        post (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COZIP]
    """

    kwargs = _get_kwargs(
        post=post,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    post: str,
    *,
    client: AuthenticatedClient | Client,
) -> COZIP | None:
    """
    Args:
        post (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COZIP
    """

    return (
        await asyncio_detailed(
            post=post,
            client=client,
        )
    ).parsed
