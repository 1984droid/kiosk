from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.acdsbtyp import ACDSBTYP
from ...types import Response


def _get_kwargs(
    dsb_typ_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/accounting_disbursement_type/{dsb_typ_id}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ACDSBTYP | None:
    if response.status_code == 200:
        response_200 = ACDSBTYP.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ACDSBTYP]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dsb_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACDSBTYP]:
    """
    Args:
        dsb_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACDSBTYP]
    """

    kwargs = _get_kwargs(
        dsb_typ_id=dsb_typ_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dsb_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ACDSBTYP | None:
    """
    Args:
        dsb_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACDSBTYP
    """

    return sync_detailed(
        dsb_typ_id=dsb_typ_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    dsb_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ACDSBTYP]:
    """
    Args:
        dsb_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ACDSBTYP]
    """

    kwargs = _get_kwargs(
        dsb_typ_id=dsb_typ_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dsb_typ_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ACDSBTYP | None:
    """
    Args:
        dsb_typ_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ACDSBTYP
    """

    return (
        await asyncio_detailed(
            dsb_typ_id=dsb_typ_id,
            client=client,
        )
    ).parsed
