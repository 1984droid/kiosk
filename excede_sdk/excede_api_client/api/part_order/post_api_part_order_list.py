from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.part_order_list_response import PartOrderListResponse
from ...models.ptsls import PTSLS
from ...types import Response


def _get_kwargs(
    *,
    body: PTSLS,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/part_order_list",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PartOrderListResponse | None:
    if response.status_code == 200:
        response_200 = PartOrderListResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PartOrderListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PTSLS,
) -> Response[PartOrderListResponse]:
    r"""Allow for a part order, and a list of part order items to be added via one call to the api.
    {
       \"CusId\": \"10034\",
       \"BrnId\": \"001\",
       \"PTSLSITM_Sls\": [
          {\"PtItm\":\"radpart 1234\", \"QtyShip\": 1},
          {\"PtItm\":\"001A/ALI 11514354\", \"QtyShip\": 1}
       ]
    }

    Args:
        body (PTSLS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PartOrderListResponse]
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
    body: PTSLS,
) -> PartOrderListResponse | None:
    r"""Allow for a part order, and a list of part order items to be added via one call to the api.
    {
       \"CusId\": \"10034\",
       \"BrnId\": \"001\",
       \"PTSLSITM_Sls\": [
          {\"PtItm\":\"radpart 1234\", \"QtyShip\": 1},
          {\"PtItm\":\"001A/ALI 11514354\", \"QtyShip\": 1}
       ]
    }

    Args:
        body (PTSLS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PartOrderListResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PTSLS,
) -> Response[PartOrderListResponse]:
    r"""Allow for a part order, and a list of part order items to be added via one call to the api.
    {
       \"CusId\": \"10034\",
       \"BrnId\": \"001\",
       \"PTSLSITM_Sls\": [
          {\"PtItm\":\"radpart 1234\", \"QtyShip\": 1},
          {\"PtItm\":\"001A/ALI 11514354\", \"QtyShip\": 1}
       ]
    }

    Args:
        body (PTSLS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PartOrderListResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PTSLS,
) -> PartOrderListResponse | None:
    r"""Allow for a part order, and a list of part order items to be added via one call to the api.
    {
       \"CusId\": \"10034\",
       \"BrnId\": \"001\",
       \"PTSLSITM_Sls\": [
          {\"PtItm\":\"radpart 1234\", \"QtyShip\": 1},
          {\"PtItm\":\"001A/ALI 11514354\", \"QtyShip\": 1}
       ]
    }

    Args:
        body (PTSLS):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PartOrderListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
