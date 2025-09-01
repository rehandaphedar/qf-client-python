from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.manzil_tafsirs_response_200 import ManzilTafsirsResponse200
from ...models.manzil_tafsirs_response_400 import ManzilTafsirsResponse400
from ...models.manzil_tafsirs_response_401 import ManzilTafsirsResponse401
from ...models.manzil_tafsirs_response_403 import ManzilTafsirsResponse403
from ...models.manzil_tafsirs_response_404 import ManzilTafsirsResponse404
from ...models.manzil_tafsirs_response_422 import ManzilTafsirsResponse422
from ...models.manzil_tafsirs_response_429 import ManzilTafsirsResponse429
from ...models.manzil_tafsirs_response_500 import ManzilTafsirsResponse500
from ...models.manzil_tafsirs_response_502 import ManzilTafsirsResponse502
from ...models.manzil_tafsirs_response_503 import ManzilTafsirsResponse503
from ...models.manzil_tafsirs_response_504 import ManzilTafsirsResponse504
from ...types import Response


def _get_kwargs(
    resource_id: float,
    manzil_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tafsirs/{resource_id}/by_manzil/{manzil_number}".format(
            resource_id=resource_id,
            manzil_number=manzil_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        ManzilTafsirsResponse200,
        ManzilTafsirsResponse400,
        ManzilTafsirsResponse401,
        ManzilTafsirsResponse403,
        ManzilTafsirsResponse404,
        ManzilTafsirsResponse422,
        ManzilTafsirsResponse429,
        ManzilTafsirsResponse500,
        ManzilTafsirsResponse502,
        ManzilTafsirsResponse503,
        ManzilTafsirsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = ManzilTafsirsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ManzilTafsirsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ManzilTafsirsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ManzilTafsirsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ManzilTafsirsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ManzilTafsirsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ManzilTafsirsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ManzilTafsirsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = ManzilTafsirsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ManzilTafsirsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ManzilTafsirsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        ManzilTafsirsResponse200,
        ManzilTafsirsResponse400,
        ManzilTafsirsResponse401,
        ManzilTafsirsResponse403,
        ManzilTafsirsResponse404,
        ManzilTafsirsResponse422,
        ManzilTafsirsResponse429,
        ManzilTafsirsResponse500,
        ManzilTafsirsResponse502,
        ManzilTafsirsResponse503,
        ManzilTafsirsResponse504,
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
    manzil_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        ManzilTafsirsResponse200,
        ManzilTafsirsResponse400,
        ManzilTafsirsResponse401,
        ManzilTafsirsResponse403,
        ManzilTafsirsResponse404,
        ManzilTafsirsResponse422,
        ManzilTafsirsResponse429,
        ManzilTafsirsResponse500,
        ManzilTafsirsResponse502,
        ManzilTafsirsResponse503,
        ManzilTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Manzil

     Get list of tafsirs for a specific Manzil.

    Args:
        resource_id (float):
        manzil_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ManzilTafsirsResponse200, ManzilTafsirsResponse400, ManzilTafsirsResponse401, ManzilTafsirsResponse403, ManzilTafsirsResponse404, ManzilTafsirsResponse422, ManzilTafsirsResponse429, ManzilTafsirsResponse500, ManzilTafsirsResponse502, ManzilTafsirsResponse503, ManzilTafsirsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        manzil_number=manzil_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource_id: float,
    manzil_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        ManzilTafsirsResponse200,
        ManzilTafsirsResponse400,
        ManzilTafsirsResponse401,
        ManzilTafsirsResponse403,
        ManzilTafsirsResponse404,
        ManzilTafsirsResponse422,
        ManzilTafsirsResponse429,
        ManzilTafsirsResponse500,
        ManzilTafsirsResponse502,
        ManzilTafsirsResponse503,
        ManzilTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Manzil

     Get list of tafsirs for a specific Manzil.

    Args:
        resource_id (float):
        manzil_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ManzilTafsirsResponse200, ManzilTafsirsResponse400, ManzilTafsirsResponse401, ManzilTafsirsResponse403, ManzilTafsirsResponse404, ManzilTafsirsResponse422, ManzilTafsirsResponse429, ManzilTafsirsResponse500, ManzilTafsirsResponse502, ManzilTafsirsResponse503, ManzilTafsirsResponse504]
    """

    return sync_detailed(
        resource_id=resource_id,
        manzil_number=manzil_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    resource_id: float,
    manzil_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        ManzilTafsirsResponse200,
        ManzilTafsirsResponse400,
        ManzilTafsirsResponse401,
        ManzilTafsirsResponse403,
        ManzilTafsirsResponse404,
        ManzilTafsirsResponse422,
        ManzilTafsirsResponse429,
        ManzilTafsirsResponse500,
        ManzilTafsirsResponse502,
        ManzilTafsirsResponse503,
        ManzilTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Manzil

     Get list of tafsirs for a specific Manzil.

    Args:
        resource_id (float):
        manzil_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ManzilTafsirsResponse200, ManzilTafsirsResponse400, ManzilTafsirsResponse401, ManzilTafsirsResponse403, ManzilTafsirsResponse404, ManzilTafsirsResponse422, ManzilTafsirsResponse429, ManzilTafsirsResponse500, ManzilTafsirsResponse502, ManzilTafsirsResponse503, ManzilTafsirsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        manzil_number=manzil_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource_id: float,
    manzil_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        ManzilTafsirsResponse200,
        ManzilTafsirsResponse400,
        ManzilTafsirsResponse401,
        ManzilTafsirsResponse403,
        ManzilTafsirsResponse404,
        ManzilTafsirsResponse422,
        ManzilTafsirsResponse429,
        ManzilTafsirsResponse500,
        ManzilTafsirsResponse502,
        ManzilTafsirsResponse503,
        ManzilTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Manzil

     Get list of tafsirs for a specific Manzil.

    Args:
        resource_id (float):
        manzil_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ManzilTafsirsResponse200, ManzilTafsirsResponse400, ManzilTafsirsResponse401, ManzilTafsirsResponse403, ManzilTafsirsResponse404, ManzilTafsirsResponse422, ManzilTafsirsResponse429, ManzilTafsirsResponse500, ManzilTafsirsResponse502, ManzilTafsirsResponse503, ManzilTafsirsResponse504]
    """

    return (
        await asyncio_detailed(
            resource_id=resource_id,
            manzil_number=manzil_number,
            client=client,
        )
    ).parsed
