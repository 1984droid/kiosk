from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.amortization_schedule import AmortizationSchedule
from ...types import Response


def _get_kwargs(
    rcr_id: str,
    unit_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": f"/api/accounting_recurring_entry/amortization_schedule/{rcr_id}/{unit_id}",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> list[AmortizationSchedule] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.text
        for response_200_item_data in _response_200:
            response_200_item = AmortizationSchedule.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[AmortizationSchedule]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    rcr_id: str,
    unit_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[AmortizationSchedule]]:
    """
    Args:
        rcr_id (str):
        unit_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[AmortizationSchedule]]
    """

    kwargs = _get_kwargs(
        rcr_id=rcr_id,
        unit_id=unit_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    rcr_id: str,
    unit_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> list[AmortizationSchedule] | None:
    """
    Args:
        rcr_id (str):
        unit_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[AmortizationSchedule]
    """

    return sync_detailed(
        rcr_id=rcr_id,
        unit_id=unit_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    rcr_id: str,
    unit_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[AmortizationSchedule]]:
    """
    Args:
        rcr_id (str):
        unit_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[AmortizationSchedule]]
    """

    kwargs = _get_kwargs(
        rcr_id=rcr_id,
        unit_id=unit_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    rcr_id: str,
    unit_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> list[AmortizationSchedule] | None:
    """
    Args:
        rcr_id (str):
        unit_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[AmortizationSchedule]
    """

    return (
        await asyncio_detailed(
            rcr_id=rcr_id,
            unit_id=unit_id,
            client=client,
        )
    ).parsed
