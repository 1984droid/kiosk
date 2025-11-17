from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.svpurtyp import SVPURTYP
from ...types import Response


def _get_kwargs(
    pur_typ_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/service_purchase_type/{pur_typ_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> SVPURTYP | None:
    if response.status_code == 200:
        response_200 = SVPURTYP.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[SVPURTYP]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    pur_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[SVPURTYP]:
    """
    Args:
        pur_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SVPURTYP]
    """

    kwargs = _get_kwargs(
        pur_typ_id=pur_typ_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pur_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> SVPURTYP | None:
    """
    Args:
        pur_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SVPURTYP
    """

    return sync_detailed(
        pur_typ_id=pur_typ_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    pur_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[SVPURTYP]:
    """
    Args:
        pur_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SVPURTYP]
    """

    kwargs = _get_kwargs(
        pur_typ_id=pur_typ_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pur_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> SVPURTYP | None:
    """
    Args:
        pur_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SVPURTYP
    """

    return (
        await asyncio_detailed(
            pur_typ_id=pur_typ_id,
            client=client,
        )
    ).parsed
