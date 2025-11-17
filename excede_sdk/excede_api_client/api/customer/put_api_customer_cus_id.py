from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cocus import COCUS
from ...types import Response


def _get_kwargs(
    cus_id: str,
    *,
    body: COCUS,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/customer/{cus_id}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> COCUS | None:
    if response.status_code == 200:
        response_200 = COCUS.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[COCUS]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    cus_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COCUS,
) -> Response[COCUS]:
    """
    Args:
        cus_id (str):
        body (COCUS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COCUS]
    """

    kwargs = _get_kwargs(
        cus_id=cus_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    cus_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COCUS,
) -> COCUS | None:
    """
    Args:
        cus_id (str):
        body (COCUS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COCUS
    """

    return sync_detailed(
        cus_id=cus_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    cus_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COCUS,
) -> Response[COCUS]:
    """
    Args:
        cus_id (str):
        body (COCUS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[COCUS]
    """

    kwargs = _get_kwargs(
        cus_id=cus_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    cus_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: COCUS,
) -> COCUS | None:
    """
    Args:
        cus_id (str):
        body (COCUS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        COCUS
    """

    return (
        await asyncio_detailed(
            cus_id=cus_id,
            client=client,
            body=body,
        )
    ).parsed
