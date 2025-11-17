from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.application_permission_request import ApplicationPermissionRequest
from ...models.power_bi_permissions_checklist import PowerBiPermissionsChecklist
from ...types import Response


def _get_kwargs(
    wsp_id: int,
    group_id: UUID,
    base_url: str,
    *,
    body: ApplicationPermissionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/analytics_powerbi/permissions/{wsp_id}/{group_id}/{base_url}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> list[PowerBiPermissionsChecklist] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.text
        for response_200_item_data in _response_200:
            response_200_item = PowerBiPermissionsChecklist.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[PowerBiPermissionsChecklist]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    wsp_id: int,
    group_id: UUID,
    base_url: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplicationPermissionRequest,
) -> Response[list[PowerBiPermissionsChecklist]]:
    """
    Args:
        wsp_id (int):
        group_id (UUID):
        base_url (str):
        body (ApplicationPermissionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PowerBiPermissionsChecklist]]
    """

    kwargs = _get_kwargs(
        wsp_id=wsp_id,
        group_id=group_id,
        base_url=base_url,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    wsp_id: int,
    group_id: UUID,
    base_url: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplicationPermissionRequest,
) -> list[PowerBiPermissionsChecklist] | None:
    """
    Args:
        wsp_id (int):
        group_id (UUID):
        base_url (str):
        body (ApplicationPermissionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PowerBiPermissionsChecklist]
    """

    return sync_detailed(
        wsp_id=wsp_id,
        group_id=group_id,
        base_url=base_url,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    wsp_id: int,
    group_id: UUID,
    base_url: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplicationPermissionRequest,
) -> Response[list[PowerBiPermissionsChecklist]]:
    """
    Args:
        wsp_id (int):
        group_id (UUID):
        base_url (str):
        body (ApplicationPermissionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PowerBiPermissionsChecklist]]
    """

    kwargs = _get_kwargs(
        wsp_id=wsp_id,
        group_id=group_id,
        base_url=base_url,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    wsp_id: int,
    group_id: UUID,
    base_url: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplicationPermissionRequest,
) -> list[PowerBiPermissionsChecklist] | None:
    """
    Args:
        wsp_id (int):
        group_id (UUID):
        base_url (str):
        body (ApplicationPermissionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PowerBiPermissionsChecklist]
    """

    return (
        await asyncio_detailed(
            wsp_id=wsp_id,
            group_id=group_id,
            base_url=base_url,
            client=client,
            body=body,
        )
    ).parsed
