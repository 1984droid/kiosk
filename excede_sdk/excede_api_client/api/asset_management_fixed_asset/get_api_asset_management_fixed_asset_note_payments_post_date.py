import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.asset_management_note_payments import AssetManagementNotePayments
from ...types import Response


def _get_kwargs(
    post_date: datetime.datetime,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/asset_management_fixed_asset_note_payments/{post_date}",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> list[AssetManagementNotePayments] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.text
        for response_200_item_data in _response_200:
            response_200_item = AssetManagementNotePayments.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[AssetManagementNotePayments]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    post_date: datetime.datetime,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[AssetManagementNotePayments]]:
    """
    Args:
        post_date (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[AssetManagementNotePayments]]
    """

    kwargs = _get_kwargs(
        post_date=post_date,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    post_date: datetime.datetime,
    *,
    client: AuthenticatedClient | Client,
) -> list[AssetManagementNotePayments] | None:
    """
    Args:
        post_date (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[AssetManagementNotePayments]
    """

    return sync_detailed(
        post_date=post_date,
        client=client,
    ).parsed


async def asyncio_detailed(
    post_date: datetime.datetime,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[AssetManagementNotePayments]]:
    """
    Args:
        post_date (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[AssetManagementNotePayments]]
    """

    kwargs = _get_kwargs(
        post_date=post_date,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    post_date: datetime.datetime,
    *,
    client: AuthenticatedClient | Client,
) -> list[AssetManagementNotePayments] | None:
    """
    Args:
        post_date (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[AssetManagementNotePayments]
    """

    return (
        await asyncio_detailed(
            post_date=post_date,
            client=client,
        )
    ).parsed
