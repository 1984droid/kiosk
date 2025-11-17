from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ptkit import PTKIT
from ...types import Response


def _get_kwargs(
    prt_id: str,
    kit_prt_id: str,
    *,
    body: PTKIT,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/part_kit/{prt_id}/{kit_prt_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PTKIT | None:
    if response.status_code == 200:
        response_200 = PTKIT.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PTKIT]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    prt_id: str,
    kit_prt_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PTKIT,
) -> Response[PTKIT]:
    """
    Args:
        prt_id (str):
        kit_prt_id (str):
        body (PTKIT):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTKIT]
    """

    kwargs = _get_kwargs(
        prt_id=prt_id,
        kit_prt_id=kit_prt_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    prt_id: str,
    kit_prt_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PTKIT,
) -> PTKIT | None:
    """
    Args:
        prt_id (str):
        kit_prt_id (str):
        body (PTKIT):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTKIT
    """

    return sync_detailed(
        prt_id=prt_id,
        kit_prt_id=kit_prt_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    prt_id: str,
    kit_prt_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PTKIT,
) -> Response[PTKIT]:
    """
    Args:
        prt_id (str):
        kit_prt_id (str):
        body (PTKIT):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTKIT]
    """

    kwargs = _get_kwargs(
        prt_id=prt_id,
        kit_prt_id=kit_prt_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    prt_id: str,
    kit_prt_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PTKIT,
) -> PTKIT | None:
    """
    Args:
        prt_id (str):
        kit_prt_id (str):
        body (PTKIT):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTKIT
    """

    return (
        await asyncio_detailed(
            prt_id=prt_id,
            kit_prt_id=kit_prt_id,
            client=client,
            body=body,
        )
    ).parsed
