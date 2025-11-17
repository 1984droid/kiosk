from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.svslsops import SVSLSOPS
from ...types import Response


def _get_kwargs(
    sls_id: str,
    ops_id: int,
    *,
    body: SVSLSOPS,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/service_order_operation/{sls_id}/{ops_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> SVSLSOPS | None:
    if response.status_code == 200:
        response_200 = SVSLSOPS.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[SVSLSOPS]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    sls_id: str,
    ops_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: SVSLSOPS,
) -> Response[SVSLSOPS]:
    """
    Args:
        sls_id (str):
        ops_id (int):
        body (SVSLSOPS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SVSLSOPS]
    """

    kwargs = _get_kwargs(
        sls_id=sls_id,
        ops_id=ops_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sls_id: str,
    ops_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: SVSLSOPS,
) -> SVSLSOPS | None:
    """
    Args:
        sls_id (str):
        ops_id (int):
        body (SVSLSOPS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SVSLSOPS
    """

    return sync_detailed(
        sls_id=sls_id,
        ops_id=ops_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    sls_id: str,
    ops_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: SVSLSOPS,
) -> Response[SVSLSOPS]:
    """
    Args:
        sls_id (str):
        ops_id (int):
        body (SVSLSOPS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SVSLSOPS]
    """

    kwargs = _get_kwargs(
        sls_id=sls_id,
        ops_id=ops_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sls_id: str,
    ops_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: SVSLSOPS,
) -> SVSLSOPS | None:
    """
    Args:
        sls_id (str):
        ops_id (int):
        body (SVSLSOPS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SVSLSOPS
    """

    return (
        await asyncio_detailed(
            sls_id=sls_id,
            ops_id=ops_id,
            client=client,
            body=body,
        )
    ).parsed
