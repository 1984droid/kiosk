from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.part_order_item_request import PartOrderItemRequest
from ...models.ptslsitm import PTSLSITM
from ...types import Response


def _get_kwargs(
    *,
    body: PartOrderItemRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/default/part_order_Item",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PTSLSITM | None:
    if response.status_code == 200:
        response_200 = PTSLSITM.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PTSLSITM]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PartOrderItemRequest,
) -> Response[PTSLSITM]:
    """Returns any default information needed for a Part Order Item
    Expecting SlsId, ItmTyp, PtItm to be passed in PartOrderItemRequest object

    Args:
        body (PartOrderItemRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTSLSITM]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: PartOrderItemRequest,
) -> PTSLSITM | None:
    """Returns any default information needed for a Part Order Item
    Expecting SlsId, ItmTyp, PtItm to be passed in PartOrderItemRequest object

    Args:
        body (PartOrderItemRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTSLSITM
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PartOrderItemRequest,
) -> Response[PTSLSITM]:
    """Returns any default information needed for a Part Order Item
    Expecting SlsId, ItmTyp, PtItm to be passed in PartOrderItemRequest object

    Args:
        body (PartOrderItemRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTSLSITM]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PartOrderItemRequest,
) -> PTSLSITM | None:
    """Returns any default information needed for a Part Order Item
    Expecting SlsId, ItmTyp, PtItm to be passed in PartOrderItemRequest object

    Args:
        body (PartOrderItemRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTSLSITM
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
