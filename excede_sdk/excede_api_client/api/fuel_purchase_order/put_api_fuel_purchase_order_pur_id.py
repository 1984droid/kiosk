from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.flpur import FLPUR
from ...types import Response


def _get_kwargs(
    pur_id: str,
    *,
    body: FLPUR,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/fuel_purchase_order/{pur_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> FLPUR | None:
    if response.status_code == 200:
        response_200 = FLPUR.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[FLPUR]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    pur_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: FLPUR,
) -> Response[FLPUR]:
    """
    Args:
        pur_id (str):
        body (FLPUR):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FLPUR]
    """

    kwargs = _get_kwargs(
        pur_id=pur_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pur_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: FLPUR,
) -> FLPUR | None:
    """
    Args:
        pur_id (str):
        body (FLPUR):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FLPUR
    """

    return sync_detailed(
        pur_id=pur_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    pur_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: FLPUR,
) -> Response[FLPUR]:
    """
    Args:
        pur_id (str):
        body (FLPUR):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FLPUR]
    """

    kwargs = _get_kwargs(
        pur_id=pur_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pur_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: FLPUR,
) -> FLPUR | None:
    """
    Args:
        pur_id (str):
        body (FLPUR):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FLPUR
    """

    return (
        await asyncio_detailed(
            pur_id=pur_id,
            client=client,
            body=body,
        )
    ).parsed
