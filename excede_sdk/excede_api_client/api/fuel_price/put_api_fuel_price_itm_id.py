from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.flpri import FLPRI
from ...types import Response


def _get_kwargs(
    itm_id: int,
    *,
    body: FLPRI,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/fuel_price/{itm_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> FLPRI | None:
    if response.status_code == 200:
        response_200 = FLPRI.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[FLPRI]:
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
    body: FLPRI,
) -> Response[FLPRI]:
    """
    Args:
        itm_id (int):
        body (FLPRI):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FLPRI]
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
    body: FLPRI,
) -> FLPRI | None:
    """
    Args:
        itm_id (int):
        body (FLPRI):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FLPRI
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
    body: FLPRI,
) -> Response[FLPRI]:
    """
    Args:
        itm_id (int):
        body (FLPRI):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FLPRI]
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
    body: FLPRI,
) -> FLPRI | None:
    """
    Args:
        itm_id (int):
        body (FLPRI):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FLPRI
    """

    return (
        await asyncio_detailed(
            itm_id=itm_id,
            client=client,
            body=body,
        )
    ).parsed
