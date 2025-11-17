from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.psapigetworkroom import PSAPIGETWORKROOM
from ...types import Response


def _get_kwargs(
    branch_id: str,
    team: str,
    body_shop: int,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/service_work_room/{branch_id}/{team}/{body_shop}",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> list[PSAPIGETWORKROOM] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.text
        for response_200_item_data in _response_200:
            response_200_item = PSAPIGETWORKROOM.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[PSAPIGETWORKROOM]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    branch_id: str,
    team: str,
    body_shop: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[PSAPIGETWORKROOM]]:
    """
    Args:
        branch_id (str):
        team (str):
        body_shop (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PSAPIGETWORKROOM]]
    """

    kwargs = _get_kwargs(
        branch_id=branch_id,
        team=team,
        body_shop=body_shop,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    branch_id: str,
    team: str,
    body_shop: int,
    *,
    client: AuthenticatedClient | Client,
) -> list[PSAPIGETWORKROOM] | None:
    """
    Args:
        branch_id (str):
        team (str):
        body_shop (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PSAPIGETWORKROOM]
    """

    return sync_detailed(
        branch_id=branch_id,
        team=team,
        body_shop=body_shop,
        client=client,
    ).parsed


async def asyncio_detailed(
    branch_id: str,
    team: str,
    body_shop: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[PSAPIGETWORKROOM]]:
    """
    Args:
        branch_id (str):
        team (str):
        body_shop (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PSAPIGETWORKROOM]]
    """

    kwargs = _get_kwargs(
        branch_id=branch_id,
        team=team,
        body_shop=body_shop,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    branch_id: str,
    team: str,
    body_shop: int,
    *,
    client: AuthenticatedClient | Client,
) -> list[PSAPIGETWORKROOM] | None:
    """
    Args:
        branch_id (str):
        team (str):
        body_shop (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PSAPIGETWORKROOM]
    """

    return (
        await asyncio_detailed(
            branch_id=branch_id,
            team=team,
            body_shop=body_shop,
            client=client,
        )
    ).parsed
