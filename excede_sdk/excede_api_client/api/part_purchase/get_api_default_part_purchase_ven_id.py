from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ptpur import PTPUR
from ...types import Response


def _get_kwargs(
    ven_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/default/part_purchase/{ven_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PTPUR | None:
    if response.status_code == 200:
        response_200 = PTPUR.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PTPUR]:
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
) -> Response[PTPUR]:
    """Returns any default information needed for a Part Purchase

    Args:
        ven_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTPUR]
    """

    kwargs = _get_kwargs(
        ven_id=ven_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ven_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> PTPUR | None:
    """Returns any default information needed for a Part Purchase

    Args:
        ven_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTPUR
    """

    return sync_detailed(
        ven_id=ven_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    ven_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PTPUR]:
    """Returns any default information needed for a Part Purchase

    Args:
        ven_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTPUR]
    """

    kwargs = _get_kwargs(
        ven_id=ven_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ven_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> PTPUR | None:
    """Returns any default information needed for a Part Purchase

    Args:
        ven_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTPUR
    """

    return (
        await asyncio_detailed(
            ven_id=ven_id,
            client=client,
        )
    ).parsed
