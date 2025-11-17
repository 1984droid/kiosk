from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ptpurtyp import PTPURTYP
from ...types import Response


def _get_kwargs(
    itm_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/part_purchase_type/{itm_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PTPURTYP | None:
    if response.status_code == 200:
        response_200 = PTPURTYP.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PTPURTYP]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    itm_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PTPURTYP]:
    """
    Args:
        itm_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTPURTYP]
    """

    kwargs = _get_kwargs(
        itm_id=itm_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    itm_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> PTPURTYP | None:
    """
    Args:
        itm_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTPURTYP
    """

    return sync_detailed(
        itm_id=itm_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    itm_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PTPURTYP]:
    """
    Args:
        itm_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PTPURTYP]
    """

    kwargs = _get_kwargs(
        itm_id=itm_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    itm_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> PTPURTYP | None:
    """
    Args:
        itm_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PTPURTYP
    """

    return (
        await asyncio_detailed(
            itm_id=itm_id,
            client=client,
        )
    ).parsed
