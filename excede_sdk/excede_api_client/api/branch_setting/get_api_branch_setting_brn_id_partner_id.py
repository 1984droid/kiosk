from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_api_branch_setting_brn_id_partner_id_response_200 import GetApiBranchSettingBrnIdPartnerIdResponse200
from ...types import Response


def _get_kwargs(
    brn_id: str,
    partner_id: int,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/branch_setting/{brn_id}/{partner_id}",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetApiBranchSettingBrnIdPartnerIdResponse200 | None:
    if response.status_code == 200:
        response_200 = GetApiBranchSettingBrnIdPartnerIdResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetApiBranchSettingBrnIdPartnerIdResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    brn_id: str,
    partner_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetApiBranchSettingBrnIdPartnerIdResponse200]:
    """Returns all Branch Settings by Branch ID and Partner ID

    Args:
        brn_id (str):
        partner_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApiBranchSettingBrnIdPartnerIdResponse200]
    """

    kwargs = _get_kwargs(
        brn_id=brn_id,
        partner_id=partner_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    brn_id: str,
    partner_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> GetApiBranchSettingBrnIdPartnerIdResponse200 | None:
    """Returns all Branch Settings by Branch ID and Partner ID

    Args:
        brn_id (str):
        partner_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApiBranchSettingBrnIdPartnerIdResponse200
    """

    return sync_detailed(
        brn_id=brn_id,
        partner_id=partner_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    brn_id: str,
    partner_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetApiBranchSettingBrnIdPartnerIdResponse200]:
    """Returns all Branch Settings by Branch ID and Partner ID

    Args:
        brn_id (str):
        partner_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetApiBranchSettingBrnIdPartnerIdResponse200]
    """

    kwargs = _get_kwargs(
        brn_id=brn_id,
        partner_id=partner_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    brn_id: str,
    partner_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> GetApiBranchSettingBrnIdPartnerIdResponse200 | None:
    """Returns all Branch Settings by Branch ID and Partner ID

    Args:
        brn_id (str):
        partner_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetApiBranchSettingBrnIdPartnerIdResponse200
    """

    return (
        await asyncio_detailed(
            brn_id=brn_id,
            partner_id=partner_id,
            client=client,
        )
    ).parsed
