from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.psscantranslate import PSSCANTRANSLATE
from ...types import Response


def _get_kwargs(
    brn_id: str,
    ven_prt_id_scan: str,
    *,
    body: PSSCANTRANSLATE,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": f"/api/barcode_translate/{brn_id}/{ven_prt_id_scan}",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PSSCANTRANSLATE | None:
    if response.status_code == 200:
        response_200 = PSSCANTRANSLATE.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[PSSCANTRANSLATE]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    brn_id: str,
    ven_prt_id_scan: str,
    *,
    client: AuthenticatedClient | Client,
    body: PSSCANTRANSLATE,
) -> Response[PSSCANTRANSLATE]:
    """
    Args:
        brn_id (str):
        ven_prt_id_scan (str):
        body (PSSCANTRANSLATE):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PSSCANTRANSLATE]
    """

    kwargs = _get_kwargs(
        brn_id=brn_id,
        ven_prt_id_scan=ven_prt_id_scan,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    brn_id: str,
    ven_prt_id_scan: str,
    *,
    client: AuthenticatedClient | Client,
    body: PSSCANTRANSLATE,
) -> PSSCANTRANSLATE | None:
    """
    Args:
        brn_id (str):
        ven_prt_id_scan (str):
        body (PSSCANTRANSLATE):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PSSCANTRANSLATE
    """

    return sync_detailed(
        brn_id=brn_id,
        ven_prt_id_scan=ven_prt_id_scan,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    brn_id: str,
    ven_prt_id_scan: str,
    *,
    client: AuthenticatedClient | Client,
    body: PSSCANTRANSLATE,
) -> Response[PSSCANTRANSLATE]:
    """
    Args:
        brn_id (str):
        ven_prt_id_scan (str):
        body (PSSCANTRANSLATE):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PSSCANTRANSLATE]
    """

    kwargs = _get_kwargs(
        brn_id=brn_id,
        ven_prt_id_scan=ven_prt_id_scan,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    brn_id: str,
    ven_prt_id_scan: str,
    *,
    client: AuthenticatedClient | Client,
    body: PSSCANTRANSLATE,
) -> PSSCANTRANSLATE | None:
    """
    Args:
        brn_id (str):
        ven_prt_id_scan (str):
        body (PSSCANTRANSLATE):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PSSCANTRANSLATE
    """

    return (
        await asyncio_detailed(
            brn_id=brn_id,
            ven_prt_id_scan=ven_prt_id_scan,
            client=client,
            body=body,
        )
    ).parsed
