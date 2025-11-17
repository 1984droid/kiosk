from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.company_form_valid_directory_result import CompanyFormValidDirectoryResult
from ...types import Response


def _get_kwargs(
    rank: int,
    frm_typ: int,
    brn_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/company_form_validate_archive/{rank}/{frm_typ}/{brn_id}",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CompanyFormValidDirectoryResult | None:
    if response.status_code == 200:
        response_200 = CompanyFormValidDirectoryResult.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CompanyFormValidDirectoryResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    rank: int,
    frm_typ: int,
    brn_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[CompanyFormValidDirectoryResult]:
    """
    Args:
        rank (int):
        frm_typ (int):
        brn_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CompanyFormValidDirectoryResult]
    """

    kwargs = _get_kwargs(
        rank=rank,
        frm_typ=frm_typ,
        brn_id=brn_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    rank: int,
    frm_typ: int,
    brn_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> CompanyFormValidDirectoryResult | None:
    """
    Args:
        rank (int):
        frm_typ (int):
        brn_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CompanyFormValidDirectoryResult
    """

    return sync_detailed(
        rank=rank,
        frm_typ=frm_typ,
        brn_id=brn_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    rank: int,
    frm_typ: int,
    brn_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[CompanyFormValidDirectoryResult]:
    """
    Args:
        rank (int):
        frm_typ (int):
        brn_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CompanyFormValidDirectoryResult]
    """

    kwargs = _get_kwargs(
        rank=rank,
        frm_typ=frm_typ,
        brn_id=brn_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    rank: int,
    frm_typ: int,
    brn_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> CompanyFormValidDirectoryResult | None:
    """
    Args:
        rank (int):
        frm_typ (int):
        brn_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CompanyFormValidDirectoryResult
    """

    return (
        await asyncio_detailed(
            rank=rank,
            frm_typ=frm_typ,
            brn_id=brn_id,
            client=client,
        )
    ).parsed
