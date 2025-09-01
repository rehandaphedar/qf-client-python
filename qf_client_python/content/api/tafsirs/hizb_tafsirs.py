from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.hizb_tafsirs_response_200 import HizbTafsirsResponse200
from ...models.hizb_tafsirs_response_400 import HizbTafsirsResponse400
from ...models.hizb_tafsirs_response_401 import HizbTafsirsResponse401
from ...models.hizb_tafsirs_response_403 import HizbTafsirsResponse403
from ...models.hizb_tafsirs_response_404 import HizbTafsirsResponse404
from ...models.hizb_tafsirs_response_422 import HizbTafsirsResponse422
from ...models.hizb_tafsirs_response_429 import HizbTafsirsResponse429
from ...models.hizb_tafsirs_response_500 import HizbTafsirsResponse500
from ...models.hizb_tafsirs_response_502 import HizbTafsirsResponse502
from ...models.hizb_tafsirs_response_503 import HizbTafsirsResponse503
from ...models.hizb_tafsirs_response_504 import HizbTafsirsResponse504
from ...types import Response


def _get_kwargs(
    resource_id: float,
    hizb_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tafsirs/{resource_id}/by_hizb/{hizb_number}".format(
            resource_id=resource_id,
            hizb_number=hizb_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        HizbTafsirsResponse200,
        HizbTafsirsResponse400,
        HizbTafsirsResponse401,
        HizbTafsirsResponse403,
        HizbTafsirsResponse404,
        HizbTafsirsResponse422,
        HizbTafsirsResponse429,
        HizbTafsirsResponse500,
        HizbTafsirsResponse502,
        HizbTafsirsResponse503,
        HizbTafsirsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = HizbTafsirsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = HizbTafsirsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = HizbTafsirsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = HizbTafsirsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = HizbTafsirsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = HizbTafsirsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = HizbTafsirsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = HizbTafsirsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = HizbTafsirsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = HizbTafsirsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = HizbTafsirsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        HizbTafsirsResponse200,
        HizbTafsirsResponse400,
        HizbTafsirsResponse401,
        HizbTafsirsResponse403,
        HizbTafsirsResponse404,
        HizbTafsirsResponse422,
        HizbTafsirsResponse429,
        HizbTafsirsResponse500,
        HizbTafsirsResponse502,
        HizbTafsirsResponse503,
        HizbTafsirsResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    resource_id: float,
    hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        HizbTafsirsResponse200,
        HizbTafsirsResponse400,
        HizbTafsirsResponse401,
        HizbTafsirsResponse403,
        HizbTafsirsResponse404,
        HizbTafsirsResponse422,
        HizbTafsirsResponse429,
        HizbTafsirsResponse500,
        HizbTafsirsResponse502,
        HizbTafsirsResponse503,
        HizbTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Hizb

     Get list of tafsirs for a specific Hizb.

    Args:
        resource_id (float):
        hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[HizbTafsirsResponse200, HizbTafsirsResponse400, HizbTafsirsResponse401, HizbTafsirsResponse403, HizbTafsirsResponse404, HizbTafsirsResponse422, HizbTafsirsResponse429, HizbTafsirsResponse500, HizbTafsirsResponse502, HizbTafsirsResponse503, HizbTafsirsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        hizb_number=hizb_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource_id: float,
    hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        HizbTafsirsResponse200,
        HizbTafsirsResponse400,
        HizbTafsirsResponse401,
        HizbTafsirsResponse403,
        HizbTafsirsResponse404,
        HizbTafsirsResponse422,
        HizbTafsirsResponse429,
        HizbTafsirsResponse500,
        HizbTafsirsResponse502,
        HizbTafsirsResponse503,
        HizbTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Hizb

     Get list of tafsirs for a specific Hizb.

    Args:
        resource_id (float):
        hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[HizbTafsirsResponse200, HizbTafsirsResponse400, HizbTafsirsResponse401, HizbTafsirsResponse403, HizbTafsirsResponse404, HizbTafsirsResponse422, HizbTafsirsResponse429, HizbTafsirsResponse500, HizbTafsirsResponse502, HizbTafsirsResponse503, HizbTafsirsResponse504]
    """

    return sync_detailed(
        resource_id=resource_id,
        hizb_number=hizb_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    resource_id: float,
    hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        HizbTafsirsResponse200,
        HizbTafsirsResponse400,
        HizbTafsirsResponse401,
        HizbTafsirsResponse403,
        HizbTafsirsResponse404,
        HizbTafsirsResponse422,
        HizbTafsirsResponse429,
        HizbTafsirsResponse500,
        HizbTafsirsResponse502,
        HizbTafsirsResponse503,
        HizbTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Hizb

     Get list of tafsirs for a specific Hizb.

    Args:
        resource_id (float):
        hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[HizbTafsirsResponse200, HizbTafsirsResponse400, HizbTafsirsResponse401, HizbTafsirsResponse403, HizbTafsirsResponse404, HizbTafsirsResponse422, HizbTafsirsResponse429, HizbTafsirsResponse500, HizbTafsirsResponse502, HizbTafsirsResponse503, HizbTafsirsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        hizb_number=hizb_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource_id: float,
    hizb_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        HizbTafsirsResponse200,
        HizbTafsirsResponse400,
        HizbTafsirsResponse401,
        HizbTafsirsResponse403,
        HizbTafsirsResponse404,
        HizbTafsirsResponse422,
        HizbTafsirsResponse429,
        HizbTafsirsResponse500,
        HizbTafsirsResponse502,
        HizbTafsirsResponse503,
        HizbTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Hizb

     Get list of tafsirs for a specific Hizb.

    Args:
        resource_id (float):
        hizb_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[HizbTafsirsResponse200, HizbTafsirsResponse400, HizbTafsirsResponse401, HizbTafsirsResponse403, HizbTafsirsResponse404, HizbTafsirsResponse422, HizbTafsirsResponse429, HizbTafsirsResponse500, HizbTafsirsResponse502, HizbTafsirsResponse503, HizbTafsirsResponse504]
    """

    return (
        await asyncio_detailed(
            resource_id=resource_id,
            hizb_number=hizb_number,
            client=client,
        )
    ).parsed
