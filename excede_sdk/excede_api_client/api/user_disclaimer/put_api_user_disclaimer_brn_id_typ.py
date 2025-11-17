from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.userdisclaimer import USERDISCLAIMER
from ...types import Response


def _get_kwargs(
    brn_id: str,
    typ: int,
    *,
    body: USERDISCLAIMER,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/user_disclaimer/{brn_id}/{typ}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> USERDISCLAIMER | None:
    if response.status_code == 200:
        response_200 = USERDISCLAIMER.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[USERDISCLAIMER]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    brn_id: str,
    typ: int,
    *,
    client: AuthenticatedClient | Client,
    body: USERDISCLAIMER,
) -> Response[USERDISCLAIMER]:
    """
    Args:
        brn_id (str):
        typ (int):
        body (USERDISCLAIMER):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[USERDISCLAIMER]
    """

    kwargs = _get_kwargs(
        brn_id=brn_id,
        typ=typ,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    brn_id: str,
    typ: int,
    *,
    client: AuthenticatedClient | Client,
    body: USERDISCLAIMER,
) -> USERDISCLAIMER | None:
    """
    Args:
        brn_id (str):
        typ (int):
        body (USERDISCLAIMER):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        USERDISCLAIMER
    """

    return sync_detailed(
        brn_id=brn_id,
        typ=typ,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    brn_id: str,
    typ: int,
    *,
    client: AuthenticatedClient | Client,
    body: USERDISCLAIMER,
) -> Response[USERDISCLAIMER]:
    """
    Args:
        brn_id (str):
        typ (int):
        body (USERDISCLAIMER):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[USERDISCLAIMER]
    """

    kwargs = _get_kwargs(
        brn_id=brn_id,
        typ=typ,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    brn_id: str,
    typ: int,
    *,
    client: AuthenticatedClient | Client,
    body: USERDISCLAIMER,
) -> USERDISCLAIMER | None:
    """
    Args:
        brn_id (str):
        typ (int):
        body (USERDISCLAIMER):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        USERDISCLAIMER
    """

    return (
        await asyncio_detailed(
            brn_id=brn_id,
            typ=typ,
            client=client,
            body=body,
        )
    ).parsed
