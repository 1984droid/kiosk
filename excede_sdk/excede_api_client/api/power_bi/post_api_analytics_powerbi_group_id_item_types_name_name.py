from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.coemp import COEMP
from ...models.power_bi_embed_config import PowerBIEmbedConfig
from ...types import Response


def _get_kwargs(
    group_id: UUID,
    item_type: str,
    name: str,
    *,
    body: COEMP,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/analytics_powerbi/{group_id}/{item_type}s/name/{name}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PowerBIEmbedConfig | None:
    if response.status_code == 200:
        response_200 = PowerBIEmbedConfig.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PowerBIEmbedConfig]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: UUID,
    item_type: str,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: COEMP,
) -> Response[PowerBIEmbedConfig]:
    """
    Args:
        group_id (UUID):
        item_type (str):
        name (str):
        body (COEMP):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PowerBIEmbedConfig]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        item_type=item_type,
        name=name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: UUID,
    item_type: str,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: COEMP,
) -> PowerBIEmbedConfig | None:
    """
    Args:
        group_id (UUID):
        item_type (str):
        name (str):
        body (COEMP):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PowerBIEmbedConfig
    """

    return sync_detailed(
        group_id=group_id,
        item_type=item_type,
        name=name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    group_id: UUID,
    item_type: str,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: COEMP,
) -> Response[PowerBIEmbedConfig]:
    """
    Args:
        group_id (UUID):
        item_type (str):
        name (str):
        body (COEMP):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PowerBIEmbedConfig]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        item_type=item_type,
        name=name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: UUID,
    item_type: str,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: COEMP,
) -> PowerBIEmbedConfig | None:
    """
    Args:
        group_id (UUID):
        item_type (str):
        name (str):
        body (COEMP):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PowerBIEmbedConfig
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            item_type=item_type,
            name=name,
            client=client,
            body=body,
        )
    ).parsed
