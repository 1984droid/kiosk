from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recurring_journal_entry_request import RecurringJournalEntryRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    rcr_id: str | Unset = UNSET,
    emp_id: str | Unset = UNSET,
    je_id: int | Unset = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["RcrId"] = rcr_id

    params["EmpId"] = emp_id

    params["JeId"] = je_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/accounting_recurring_journal_entry",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RecurringJournalEntryRequest | None:
    if response.status_code == 200:
        response_200 = RecurringJournalEntryRequest.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RecurringJournalEntryRequest]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    rcr_id: str | Unset = UNSET,
    emp_id: str | Unset = UNSET,
    je_id: int | Unset = UNSET,
) -> Response[RecurringJournalEntryRequest]:
    """
    Args:
        rcr_id (str | Unset):
        emp_id (str | Unset):
        je_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RecurringJournalEntryRequest]
    """

    kwargs = _get_kwargs(
        rcr_id=rcr_id,
        emp_id=emp_id,
        je_id=je_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    rcr_id: str | Unset = UNSET,
    emp_id: str | Unset = UNSET,
    je_id: int | Unset = UNSET,
) -> RecurringJournalEntryRequest | None:
    """
    Args:
        rcr_id (str | Unset):
        emp_id (str | Unset):
        je_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RecurringJournalEntryRequest
    """

    return sync_detailed(
        client=client,
        rcr_id=rcr_id,
        emp_id=emp_id,
        je_id=je_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    rcr_id: str | Unset = UNSET,
    emp_id: str | Unset = UNSET,
    je_id: int | Unset = UNSET,
) -> Response[RecurringJournalEntryRequest]:
    """
    Args:
        rcr_id (str | Unset):
        emp_id (str | Unset):
        je_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RecurringJournalEntryRequest]
    """

    kwargs = _get_kwargs(
        rcr_id=rcr_id,
        emp_id=emp_id,
        je_id=je_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    rcr_id: str | Unset = UNSET,
    emp_id: str | Unset = UNSET,
    je_id: int | Unset = UNSET,
) -> RecurringJournalEntryRequest | None:
    """
    Args:
        rcr_id (str | Unset):
        emp_id (str | Unset):
        je_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RecurringJournalEntryRequest
    """

    return (
        await asyncio_detailed(
            client=client,
            rcr_id=rcr_id,
            emp_id=emp_id,
            je_id=je_id,
        )
    ).parsed
