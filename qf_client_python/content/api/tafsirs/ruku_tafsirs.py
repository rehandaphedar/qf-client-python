from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ruku_tafsirs_response_200 import RukuTafsirsResponse200
from ...models.ruku_tafsirs_response_400 import RukuTafsirsResponse400
from ...models.ruku_tafsirs_response_401 import RukuTafsirsResponse401
from ...models.ruku_tafsirs_response_403 import RukuTafsirsResponse403
from ...models.ruku_tafsirs_response_404 import RukuTafsirsResponse404
from ...models.ruku_tafsirs_response_422 import RukuTafsirsResponse422
from ...models.ruku_tafsirs_response_429 import RukuTafsirsResponse429
from ...models.ruku_tafsirs_response_500 import RukuTafsirsResponse500
from ...models.ruku_tafsirs_response_502 import RukuTafsirsResponse502
from ...models.ruku_tafsirs_response_503 import RukuTafsirsResponse503
from ...models.ruku_tafsirs_response_504 import RukuTafsirsResponse504
from ...types import Response


def _get_kwargs(
    resource_id: float,
    ruku_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tafsirs/{resource_id}/by_ruku/{ruku_number}".format(
            resource_id=resource_id,
            ruku_number=ruku_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        RukuTafsirsResponse200,
        RukuTafsirsResponse400,
        RukuTafsirsResponse401,
        RukuTafsirsResponse403,
        RukuTafsirsResponse404,
        RukuTafsirsResponse422,
        RukuTafsirsResponse429,
        RukuTafsirsResponse500,
        RukuTafsirsResponse502,
        RukuTafsirsResponse503,
        RukuTafsirsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = RukuTafsirsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = RukuTafsirsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = RukuTafsirsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = RukuTafsirsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = RukuTafsirsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = RukuTafsirsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = RukuTafsirsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RukuTafsirsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = RukuTafsirsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = RukuTafsirsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = RukuTafsirsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        RukuTafsirsResponse200,
        RukuTafsirsResponse400,
        RukuTafsirsResponse401,
        RukuTafsirsResponse403,
        RukuTafsirsResponse404,
        RukuTafsirsResponse422,
        RukuTafsirsResponse429,
        RukuTafsirsResponse500,
        RukuTafsirsResponse502,
        RukuTafsirsResponse503,
        RukuTafsirsResponse504,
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
    ruku_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        RukuTafsirsResponse200,
        RukuTafsirsResponse400,
        RukuTafsirsResponse401,
        RukuTafsirsResponse403,
        RukuTafsirsResponse404,
        RukuTafsirsResponse422,
        RukuTafsirsResponse429,
        RukuTafsirsResponse500,
        RukuTafsirsResponse502,
        RukuTafsirsResponse503,
        RukuTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Ruku

     Get list of tafsirs for a specific Ruku.

    Args:
        resource_id (float):
        ruku_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RukuTafsirsResponse200, RukuTafsirsResponse400, RukuTafsirsResponse401, RukuTafsirsResponse403, RukuTafsirsResponse404, RukuTafsirsResponse422, RukuTafsirsResponse429, RukuTafsirsResponse500, RukuTafsirsResponse502, RukuTafsirsResponse503, RukuTafsirsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        ruku_number=ruku_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource_id: float,
    ruku_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        RukuTafsirsResponse200,
        RukuTafsirsResponse400,
        RukuTafsirsResponse401,
        RukuTafsirsResponse403,
        RukuTafsirsResponse404,
        RukuTafsirsResponse422,
        RukuTafsirsResponse429,
        RukuTafsirsResponse500,
        RukuTafsirsResponse502,
        RukuTafsirsResponse503,
        RukuTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Ruku

     Get list of tafsirs for a specific Ruku.

    Args:
        resource_id (float):
        ruku_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RukuTafsirsResponse200, RukuTafsirsResponse400, RukuTafsirsResponse401, RukuTafsirsResponse403, RukuTafsirsResponse404, RukuTafsirsResponse422, RukuTafsirsResponse429, RukuTafsirsResponse500, RukuTafsirsResponse502, RukuTafsirsResponse503, RukuTafsirsResponse504]
    """

    return sync_detailed(
        resource_id=resource_id,
        ruku_number=ruku_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    resource_id: float,
    ruku_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        RukuTafsirsResponse200,
        RukuTafsirsResponse400,
        RukuTafsirsResponse401,
        RukuTafsirsResponse403,
        RukuTafsirsResponse404,
        RukuTafsirsResponse422,
        RukuTafsirsResponse429,
        RukuTafsirsResponse500,
        RukuTafsirsResponse502,
        RukuTafsirsResponse503,
        RukuTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Ruku

     Get list of tafsirs for a specific Ruku.

    Args:
        resource_id (float):
        ruku_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RukuTafsirsResponse200, RukuTafsirsResponse400, RukuTafsirsResponse401, RukuTafsirsResponse403, RukuTafsirsResponse404, RukuTafsirsResponse422, RukuTafsirsResponse429, RukuTafsirsResponse500, RukuTafsirsResponse502, RukuTafsirsResponse503, RukuTafsirsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        ruku_number=ruku_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource_id: float,
    ruku_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        RukuTafsirsResponse200,
        RukuTafsirsResponse400,
        RukuTafsirsResponse401,
        RukuTafsirsResponse403,
        RukuTafsirsResponse404,
        RukuTafsirsResponse422,
        RukuTafsirsResponse429,
        RukuTafsirsResponse500,
        RukuTafsirsResponse502,
        RukuTafsirsResponse503,
        RukuTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Ruku

     Get list of tafsirs for a specific Ruku.

    Args:
        resource_id (float):
        ruku_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RukuTafsirsResponse200, RukuTafsirsResponse400, RukuTafsirsResponse401, RukuTafsirsResponse403, RukuTafsirsResponse404, RukuTafsirsResponse422, RukuTafsirsResponse429, RukuTafsirsResponse500, RukuTafsirsResponse502, RukuTafsirsResponse503, RukuTafsirsResponse504]
    """

    return (
        await asyncio_detailed(
            resource_id=resource_id,
            ruku_number=ruku_number,
            client=client,
        )
    ).parsed
