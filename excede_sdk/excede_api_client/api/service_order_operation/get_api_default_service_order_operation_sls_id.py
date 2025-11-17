from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.svslsops import SVSLSOPS
from ...types import Response


def _get_kwargs(
    sls_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/default/service_order_operation/{sls_id}",
    }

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
    *,
    client: AuthenticatedClient | Client,
) -> Response[SVSLSOPS]:
    """Returns any default information needed for a Service Order Operation.

    Args:
        sls_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SVSLSOPS]
    """

    kwargs = _get_kwargs(
        sls_id=sls_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sls_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> SVSLSOPS | None:
    """Returns any default information needed for a Service Order Operation.

    Args:
        sls_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SVSLSOPS
    """

    return sync_detailed(
        sls_id=sls_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    sls_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[SVSLSOPS]:
    """Returns any default information needed for a Service Order Operation.

    Args:
        sls_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SVSLSOPS]
    """

    kwargs = _get_kwargs(
        sls_id=sls_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sls_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> SVSLSOPS | None:
    """Returns any default information needed for a Service Order Operation.

    Args:
        sls_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SVSLSOPS
    """

    return (
        await asyncio_detailed(
            sls_id=sls_id,
            client=client,
        )
    ).parsed
