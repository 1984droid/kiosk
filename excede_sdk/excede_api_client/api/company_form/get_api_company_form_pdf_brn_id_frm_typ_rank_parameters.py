from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import Response


def _get_kwargs(
    brn_id: str,
    frm_typ: int,
    rank: int,
    parameters: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/company_form_pdf/{brn_id}/{frm_typ}/{rank}/{parameters}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 200:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    brn_id: str,
    frm_typ: int,
    rank: int,
    parameters: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any]:
    """Returns PDF data for the requested Form.

    Args:
        brn_id (str):
        frm_typ (int):
        rank (int):
        parameters (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        brn_id=brn_id,
        frm_typ=frm_typ,
        rank=rank,
        parameters=parameters,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    brn_id: str,
    frm_typ: int,
    rank: int,
    parameters: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any]:
    """Returns PDF data for the requested Form.

    Args:
        brn_id (str):
        frm_typ (int):
        rank (int):
        parameters (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        brn_id=brn_id,
        frm_typ=frm_typ,
        rank=rank,
        parameters=parameters,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
