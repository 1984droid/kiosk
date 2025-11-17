from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.put_api_pbi_application_permission_product_id_body import PutApiPbiApplicationPermissionProductIdBody
from ...models.put_api_pbi_application_permission_product_id_response_200 import (
    PutApiPbiApplicationPermissionProductIdResponse200,
)
from ...types import Response


def _get_kwargs(
    product_id: str,
    *,
    body: PutApiPbiApplicationPermissionProductIdBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/pbi_application_permission/{product_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PutApiPbiApplicationPermissionProductIdResponse200 | None:
    if response.status_code == 200:
        response_200 = PutApiPbiApplicationPermissionProductIdResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PutApiPbiApplicationPermissionProductIdResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutApiPbiApplicationPermissionProductIdBody,
) -> Response[PutApiPbiApplicationPermissionProductIdResponse200]:
    """
    Args:
        product_id (str):
        body (PutApiPbiApplicationPermissionProductIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PutApiPbiApplicationPermissionProductIdResponse200]
    """

    kwargs = _get_kwargs(
        product_id=product_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    product_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutApiPbiApplicationPermissionProductIdBody,
) -> PutApiPbiApplicationPermissionProductIdResponse200 | None:
    """
    Args:
        product_id (str):
        body (PutApiPbiApplicationPermissionProductIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PutApiPbiApplicationPermissionProductIdResponse200
    """

    return sync_detailed(
        product_id=product_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    product_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutApiPbiApplicationPermissionProductIdBody,
) -> Response[PutApiPbiApplicationPermissionProductIdResponse200]:
    """
    Args:
        product_id (str):
        body (PutApiPbiApplicationPermissionProductIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PutApiPbiApplicationPermissionProductIdResponse200]
    """

    kwargs = _get_kwargs(
        product_id=product_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    product_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PutApiPbiApplicationPermissionProductIdBody,
) -> PutApiPbiApplicationPermissionProductIdResponse200 | None:
    """
    Args:
        product_id (str):
        body (PutApiPbiApplicationPermissionProductIdBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PutApiPbiApplicationPermissionProductIdResponse200
    """

    return (
        await asyncio_detailed(
            product_id=product_id,
            client=client,
            body=body,
        )
    ).parsed
