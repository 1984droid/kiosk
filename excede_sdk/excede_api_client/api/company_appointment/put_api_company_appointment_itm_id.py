from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.coapt import COAPT
from ...types import Response


def _get_kwargs(
    itm_id: int,
    *,
    body: COAPT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/company_appointment/{itm_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> COAPT | None:
    if response.status_code == 200:
        response_200 = COAPT.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[COAPT]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    itm_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: COAPT,
) -> Response[COAPT]:
    """
    Args:
        itm_id (int):
        body (COAPT):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COAPT]
    """

    kwargs = _get_kwargs(
        itm_id=itm_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    itm_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: COAPT,
) -> COAPT | None:
    """
    Args:
        itm_id (int):
        body (COAPT):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COAPT
    """

    return sync_detailed(
        itm_id=itm_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    itm_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: COAPT,
) -> Response[COAPT]:
    """
    Args:
        itm_id (int):
        body (COAPT):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COAPT]
    """

    kwargs = _get_kwargs(
        itm_id=itm_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    itm_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: COAPT,
) -> COAPT | None:
    """
    Args:
        itm_id (int):
        body (COAPT):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COAPT
    """

    return (
        await asyncio_detailed(
            itm_id=itm_id,
            client=client,
            body=body,
        )
    ).parsed
