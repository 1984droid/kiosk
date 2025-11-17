from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.psapicofrmsel import PSAPICOFRMSEL
from ...types import Response


def _get_kwargs(
    brn_id: str,
    frm_typ: int,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/company_form_rank_one/{brn_id}/{frm_typ}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PSAPICOFRMSEL | None:
    if response.status_code == 200:
        response_200 = PSAPICOFRMSEL.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PSAPICOFRMSEL]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    brn_id: str,
    frm_typ: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PSAPICOFRMSEL]:
    """
    Args:
        brn_id (str):
        frm_typ (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PSAPICOFRMSEL]
    """

    kwargs = _get_kwargs(
        brn_id=brn_id,
        frm_typ=frm_typ,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    brn_id: str,
    frm_typ: int,
    *,
    client: AuthenticatedClient | Client,
) -> PSAPICOFRMSEL | None:
    """
    Args:
        brn_id (str):
        frm_typ (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PSAPICOFRMSEL
    """

    return sync_detailed(
        brn_id=brn_id,
        frm_typ=frm_typ,
        client=client,
    ).parsed


async def asyncio_detailed(
    brn_id: str,
    frm_typ: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[PSAPICOFRMSEL]:
    """
    Args:
        brn_id (str):
        frm_typ (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PSAPICOFRMSEL]
    """

    kwargs = _get_kwargs(
        brn_id=brn_id,
        frm_typ=frm_typ,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    brn_id: str,
    frm_typ: int,
    *,
    client: AuthenticatedClient | Client,
) -> PSAPICOFRMSEL | None:
    """
    Args:
        brn_id (str):
        frm_typ (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PSAPICOFRMSEL
    """

    return (
        await asyncio_detailed(
            brn_id=brn_id,
            frm_typ=frm_typ,
            client=client,
        )
    ).parsed
