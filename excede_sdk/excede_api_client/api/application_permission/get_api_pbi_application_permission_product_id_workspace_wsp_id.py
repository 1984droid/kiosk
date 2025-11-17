from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_api_pbi_application_permission_product_id_workspace_wsp_id_response_200 import (
    GetApiPbiApplicationPermissionProductIdWorkspaceWspIdResponse200,
)
from ...types import Response


def _get_kwargs(
    product_id: str,
    wsp_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/pbi_application_permission/{product_id}/workspace/{wsp_id}",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetApiPbiApplicationPermissionProductIdWorkspaceWspIdResponse200 | None:
    if response.status_code == 200:
        response_200 = GetApiPbiApplicationPermissionProductIdWorkspaceWspIdResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetApiPbiApplicationPermissionProductIdWorkspaceWspIdResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_id: str,
    wsp_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetApiPbiApplicationPermissionProductIdWorkspaceWspIdResponse200]:
    """
    Args:
        product_id (str):
        wsp_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApiPbiApplicationPermissionProductIdWorkspaceWspIdResponse200]
    """

    kwargs = _get_kwargs(
        product_id=product_id,
        wsp_id=wsp_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    product_id: str,
    wsp_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> GetApiPbiApplicationPermissionProductIdWorkspaceWspIdResponse200 | None:
    """
    Args:
        product_id (str):
        wsp_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApiPbiApplicationPermissionProductIdWorkspaceWspIdResponse200
    """

    return sync_detailed(
        product_id=product_id,
        wsp_id=wsp_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    product_id: str,
    wsp_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetApiPbiApplicationPermissionProductIdWorkspaceWspIdResponse200]:
    """
    Args:
        product_id (str):
        wsp_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApiPbiApplicationPermissionProductIdWorkspaceWspIdResponse200]
    """

    kwargs = _get_kwargs(
        product_id=product_id,
        wsp_id=wsp_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    product_id: str,
    wsp_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> GetApiPbiApplicationPermissionProductIdWorkspaceWspIdResponse200 | None:
    """
    Args:
        product_id (str):
        wsp_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApiPbiApplicationPermissionProductIdWorkspaceWspIdResponse200
    """

    return (
        await asyncio_detailed(
            product_id=product_id,
            wsp_id=wsp_id,
            client=client,
        )
    ).parsed
