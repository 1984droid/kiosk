from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.svslstyp import SVSLSTYP
from ...types import Response


def _get_kwargs(
    sls_typ_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/service_order_type/{sls_typ_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> SVSLSTYP | None:
    if response.status_code == 200:
        response_200 = SVSLSTYP.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[SVSLSTYP]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    sls_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[SVSLSTYP]:
    """
    Args:
        sls_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SVSLSTYP]
    """

    kwargs = _get_kwargs(
        sls_typ_id=sls_typ_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sls_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> SVSLSTYP | None:
    """
    Args:
        sls_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SVSLSTYP
    """

    return sync_detailed(
        sls_typ_id=sls_typ_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    sls_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[SVSLSTYP]:
    """
    Args:
        sls_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SVSLSTYP]
    """

    kwargs = _get_kwargs(
        sls_typ_id=sls_typ_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sls_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> SVSLSTYP | None:
    """
    Args:
        sls_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SVSLSTYP
    """

    return (
        await asyncio_detailed(
            sls_typ_id=sls_typ_id,
            client=client,
        )
    ).parsed
