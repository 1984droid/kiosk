from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.coctlpur import COCTLPUR
from ...types import Response


def _get_kwargs(
    brn_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/company_purchase_control/{brn_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> COCTLPUR | None:
    if response.status_code == 200:
        response_200 = COCTLPUR.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[COCTLPUR]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    brn_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COCTLPUR]:
    """
    Args:
        brn_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COCTLPUR]
    """

    kwargs = _get_kwargs(
        brn_id=brn_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    brn_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> COCTLPUR | None:
    """
    Args:
        brn_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COCTLPUR
    """

    return sync_detailed(
        brn_id=brn_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    brn_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[COCTLPUR]:
    """
    Args:
        brn_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COCTLPUR]
    """

    kwargs = _get_kwargs(
        brn_id=brn_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    brn_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> COCTLPUR | None:
    """
    Args:
        brn_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COCTLPUR
    """

    return (
        await asyncio_detailed(
            brn_id=brn_id,
            client=client,
        )
    ).parsed
