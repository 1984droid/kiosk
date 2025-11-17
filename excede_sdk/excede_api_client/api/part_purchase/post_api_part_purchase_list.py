from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ptpur import PTPUR
from ...models.purchase_order_list_response import PurchaseOrderListResponse
from ...types import Response


def _get_kwargs(
    *,
    body: PTPUR,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/part_purchase_list",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PurchaseOrderListResponse | None:
    if response.status_code == 200:
        response_200 = PurchaseOrderListResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PurchaseOrderListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PTPUR,
) -> Response[PurchaseOrderListResponse]:
    r"""Allow for a part purchase order, and a list of part purchase order items to be added via one call to
    the api.
    {
       \"VenId\": \"\",
       \"BrnId\": \"001\",
       \"PTPURITM_Pur\": [
          {\"PtItm\":\"radpart 1234\", \"QtyOrder\": 1, \"Reason\":\"test\"},
          {\"PtItm\":\"001A/ALI 11514354\", \"QtyOrder\": 1, \"Reason\":\"test\"}
       ]
    }

    Args:
        body (PTPUR):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PurchaseOrderListResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: PTPUR,
) -> PurchaseOrderListResponse | None:
    r"""Allow for a part purchase order, and a list of part purchase order items to be added via one call to
    the api.
    {
       \"VenId\": \"\",
       \"BrnId\": \"001\",
       \"PTPURITM_Pur\": [
          {\"PtItm\":\"radpart 1234\", \"QtyOrder\": 1, \"Reason\":\"test\"},
          {\"PtItm\":\"001A/ALI 11514354\", \"QtyOrder\": 1, \"Reason\":\"test\"}
       ]
    }

    Args:
        body (PTPUR):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PurchaseOrderListResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PTPUR,
) -> Response[PurchaseOrderListResponse]:
    r"""Allow for a part purchase order, and a list of part purchase order items to be added via one call to
    the api.
    {
       \"VenId\": \"\",
       \"BrnId\": \"001\",
       \"PTPURITM_Pur\": [
          {\"PtItm\":\"radpart 1234\", \"QtyOrder\": 1, \"Reason\":\"test\"},
          {\"PtItm\":\"001A/ALI 11514354\", \"QtyOrder\": 1, \"Reason\":\"test\"}
       ]
    }

    Args:
        body (PTPUR):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PurchaseOrderListResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PTPUR,
) -> PurchaseOrderListResponse | None:
    r"""Allow for a part purchase order, and a list of part purchase order items to be added via one call to
    the api.
    {
       \"VenId\": \"\",
       \"BrnId\": \"001\",
       \"PTPURITM_Pur\": [
          {\"PtItm\":\"radpart 1234\", \"QtyOrder\": 1, \"Reason\":\"test\"},
          {\"PtItm\":\"001A/ALI 11514354\", \"QtyOrder\": 1, \"Reason\":\"test\"}
       ]
    }

    Args:
        body (PTPUR):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PurchaseOrderListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
