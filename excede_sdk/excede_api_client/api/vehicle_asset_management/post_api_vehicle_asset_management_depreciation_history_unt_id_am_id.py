from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.asset_management_depreciation_history import AssetManagementDepreciationHistory
from ...types import Response


def _get_kwargs(
    unt_id: str,
    am_id: int,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/vehicle_asset_management_depreciation_history/{unt_id}/{am_id}",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> list[AssetManagementDepreciationHistory] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.text
        for response_200_item_data in _response_200:
            response_200_item = AssetManagementDepreciationHistory.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[AssetManagementDepreciationHistory]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    unt_id: str,
    am_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[AssetManagementDepreciationHistory]]:
    """
    Args:
        unt_id (str):
        am_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[AssetManagementDepreciationHistory]]
    """

    kwargs = _get_kwargs(
        unt_id=unt_id,
        am_id=am_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    unt_id: str,
    am_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> list[AssetManagementDepreciationHistory] | None:
    """
    Args:
        unt_id (str):
        am_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[AssetManagementDepreciationHistory]
    """

    return sync_detailed(
        unt_id=unt_id,
        am_id=am_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    unt_id: str,
    am_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[AssetManagementDepreciationHistory]]:
    """
    Args:
        unt_id (str):
        am_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[AssetManagementDepreciationHistory]]
    """

    kwargs = _get_kwargs(
        unt_id=unt_id,
        am_id=am_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    unt_id: str,
    am_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> list[AssetManagementDepreciationHistory] | None:
    """
    Args:
        unt_id (str):
        am_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[AssetManagementDepreciationHistory]
    """

    return (
        await asyncio_detailed(
            unt_id=unt_id,
            am_id=am_id,
            client=client,
        )
    ).parsed
