import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.psapiamvhdep import PSAPIAMVHDEP
from ...types import Response


def _get_kwargs(
    post_date: datetime.datetime,
    unit_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/vehicle_asset_management_depreciations/{post_date}/{unit_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[PSAPIAMVHDEP] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.text
        for response_200_item_data in _response_200:
            response_200_item = PSAPIAMVHDEP.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[list[PSAPIAMVHDEP]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    post_date: datetime.datetime,
    unit_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[PSAPIAMVHDEP]]:
    """
    Args:
        post_date (datetime.datetime):
        unit_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PSAPIAMVHDEP]]
    """

    kwargs = _get_kwargs(
        post_date=post_date,
        unit_id=unit_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    post_date: datetime.datetime,
    unit_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> list[PSAPIAMVHDEP] | None:
    """
    Args:
        post_date (datetime.datetime):
        unit_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PSAPIAMVHDEP]
    """

    return sync_detailed(
        post_date=post_date,
        unit_id=unit_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    post_date: datetime.datetime,
    unit_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[PSAPIAMVHDEP]]:
    """
    Args:
        post_date (datetime.datetime):
        unit_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PSAPIAMVHDEP]]
    """

    kwargs = _get_kwargs(
        post_date=post_date,
        unit_id=unit_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    post_date: datetime.datetime,
    unit_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> list[PSAPIAMVHDEP] | None:
    """
    Args:
        post_date (datetime.datetime):
        unit_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PSAPIAMVHDEP]
    """

    return (
        await asyncio_detailed(
            post_date=post_date,
            unit_id=unit_id,
            client=client,
        )
    ).parsed
