from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.pspbireportbookmark import PSPBIREPORTBOOKMARK
from ...types import Response


def _get_kwargs(
    group_id: UUID,
    emp_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/analytics_powerbi/bookmarks/{group_id}/{emp_id}",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> list[PSPBIREPORTBOOKMARK] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.text
        for response_200_item_data in _response_200:
            response_200_item = PSPBIREPORTBOOKMARK.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[PSPBIREPORTBOOKMARK]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: UUID,
    emp_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[PSPBIREPORTBOOKMARK]]:
    """
    Args:
        group_id (UUID):
        emp_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PSPBIREPORTBOOKMARK]]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        emp_id=emp_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: UUID,
    emp_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> list[PSPBIREPORTBOOKMARK] | None:
    """
    Args:
        group_id (UUID):
        emp_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PSPBIREPORTBOOKMARK]
    """

    return sync_detailed(
        group_id=group_id,
        emp_id=emp_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    group_id: UUID,
    emp_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[PSPBIREPORTBOOKMARK]]:
    """
    Args:
        group_id (UUID):
        emp_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PSPBIREPORTBOOKMARK]]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        emp_id=emp_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: UUID,
    emp_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> list[PSPBIREPORTBOOKMARK] | None:
    """
    Args:
        group_id (UUID):
        emp_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PSPBIREPORTBOOKMARK]
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            emp_id=emp_id,
            client=client,
        )
    ).parsed
