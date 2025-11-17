from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ptbin import PTBIN
from ...types import Response


def _get_kwargs(
    brn_id: str,
    bin_id: str,
    *,
    body: PTBIN,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/part_bin/{brn_id}/{bin_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PTBIN | None:
    if response.status_code == 200:
        response_200 = PTBIN.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PTBIN]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    brn_id: str,
    bin_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PTBIN,
) -> Response[PTBIN]:
    """
    Args:
        brn_id (str):
        bin_id (str):
        body (PTBIN):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTBIN]
    """

    kwargs = _get_kwargs(
        brn_id=brn_id,
        bin_id=bin_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    brn_id: str,
    bin_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PTBIN,
) -> PTBIN | None:
    """
    Args:
        brn_id (str):
        bin_id (str):
        body (PTBIN):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTBIN
    """

    return sync_detailed(
        brn_id=brn_id,
        bin_id=bin_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    brn_id: str,
    bin_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PTBIN,
) -> Response[PTBIN]:
    """
    Args:
        brn_id (str):
        bin_id (str):
        body (PTBIN):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTBIN]
    """

    kwargs = _get_kwargs(
        brn_id=brn_id,
        bin_id=bin_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    brn_id: str,
    bin_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: PTBIN,
) -> PTBIN | None:
    """
    Args:
        brn_id (str):
        bin_id (str):
        body (PTBIN):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTBIN
    """

    return (
        await asyncio_detailed(
            brn_id=brn_id,
            bin_id=bin_id,
            client=client,
            body=body,
        )
    ).parsed
