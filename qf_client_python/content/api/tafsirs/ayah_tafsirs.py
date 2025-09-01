from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ayah_tafsirs_response_200 import AyahTafsirsResponse200
from ...models.ayah_tafsirs_response_400 import AyahTafsirsResponse400
from ...models.ayah_tafsirs_response_401 import AyahTafsirsResponse401
from ...models.ayah_tafsirs_response_403 import AyahTafsirsResponse403
from ...models.ayah_tafsirs_response_404 import AyahTafsirsResponse404
from ...models.ayah_tafsirs_response_422 import AyahTafsirsResponse422
from ...models.ayah_tafsirs_response_429 import AyahTafsirsResponse429
from ...models.ayah_tafsirs_response_500 import AyahTafsirsResponse500
from ...models.ayah_tafsirs_response_502 import AyahTafsirsResponse502
from ...models.ayah_tafsirs_response_503 import AyahTafsirsResponse503
from ...models.ayah_tafsirs_response_504 import AyahTafsirsResponse504
from ...types import Response


def _get_kwargs(
    resource_id: float,
    ayah_key: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/tafsirs/{resource_id}/by_ayah/{ayah_key}".format(
            resource_id=resource_id,
            ayah_key=ayah_key,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        AyahTafsirsResponse200,
        AyahTafsirsResponse400,
        AyahTafsirsResponse401,
        AyahTafsirsResponse403,
        AyahTafsirsResponse404,
        AyahTafsirsResponse422,
        AyahTafsirsResponse429,
        AyahTafsirsResponse500,
        AyahTafsirsResponse502,
        AyahTafsirsResponse503,
        AyahTafsirsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = AyahTafsirsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = AyahTafsirsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = AyahTafsirsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = AyahTafsirsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = AyahTafsirsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = AyahTafsirsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = AyahTafsirsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = AyahTafsirsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = AyahTafsirsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = AyahTafsirsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = AyahTafsirsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        AyahTafsirsResponse200,
        AyahTafsirsResponse400,
        AyahTafsirsResponse401,
        AyahTafsirsResponse403,
        AyahTafsirsResponse404,
        AyahTafsirsResponse422,
        AyahTafsirsResponse429,
        AyahTafsirsResponse500,
        AyahTafsirsResponse502,
        AyahTafsirsResponse503,
        AyahTafsirsResponse504,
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
    ayah_key: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        AyahTafsirsResponse200,
        AyahTafsirsResponse400,
        AyahTafsirsResponse401,
        AyahTafsirsResponse403,
        AyahTafsirsResponse404,
        AyahTafsirsResponse422,
        AyahTafsirsResponse429,
        AyahTafsirsResponse500,
        AyahTafsirsResponse502,
        AyahTafsirsResponse503,
        AyahTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Ayah

     Get list of tafsirs for a specific Ayah.

    Args:
        resource_id (float):
        ayah_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[AyahTafsirsResponse200, AyahTafsirsResponse400, AyahTafsirsResponse401, AyahTafsirsResponse403, AyahTafsirsResponse404, AyahTafsirsResponse422, AyahTafsirsResponse429, AyahTafsirsResponse500, AyahTafsirsResponse502, AyahTafsirsResponse503, AyahTafsirsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        ayah_key=ayah_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource_id: float,
    ayah_key: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        AyahTafsirsResponse200,
        AyahTafsirsResponse400,
        AyahTafsirsResponse401,
        AyahTafsirsResponse403,
        AyahTafsirsResponse404,
        AyahTafsirsResponse422,
        AyahTafsirsResponse429,
        AyahTafsirsResponse500,
        AyahTafsirsResponse502,
        AyahTafsirsResponse503,
        AyahTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Ayah

     Get list of tafsirs for a specific Ayah.

    Args:
        resource_id (float):
        ayah_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[AyahTafsirsResponse200, AyahTafsirsResponse400, AyahTafsirsResponse401, AyahTafsirsResponse403, AyahTafsirsResponse404, AyahTafsirsResponse422, AyahTafsirsResponse429, AyahTafsirsResponse500, AyahTafsirsResponse502, AyahTafsirsResponse503, AyahTafsirsResponse504]
    """

    return sync_detailed(
        resource_id=resource_id,
        ayah_key=ayah_key,
        client=client,
    ).parsed


async def asyncio_detailed(
    resource_id: float,
    ayah_key: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        AyahTafsirsResponse200,
        AyahTafsirsResponse400,
        AyahTafsirsResponse401,
        AyahTafsirsResponse403,
        AyahTafsirsResponse404,
        AyahTafsirsResponse422,
        AyahTafsirsResponse429,
        AyahTafsirsResponse500,
        AyahTafsirsResponse502,
        AyahTafsirsResponse503,
        AyahTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Ayah

     Get list of tafsirs for a specific Ayah.

    Args:
        resource_id (float):
        ayah_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[AyahTafsirsResponse200, AyahTafsirsResponse400, AyahTafsirsResponse401, AyahTafsirsResponse403, AyahTafsirsResponse404, AyahTafsirsResponse422, AyahTafsirsResponse429, AyahTafsirsResponse500, AyahTafsirsResponse502, AyahTafsirsResponse503, AyahTafsirsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        ayah_key=ayah_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource_id: float,
    ayah_key: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        AyahTafsirsResponse200,
        AyahTafsirsResponse400,
        AyahTafsirsResponse401,
        AyahTafsirsResponse403,
        AyahTafsirsResponse404,
        AyahTafsirsResponse422,
        AyahTafsirsResponse429,
        AyahTafsirsResponse500,
        AyahTafsirsResponse502,
        AyahTafsirsResponse503,
        AyahTafsirsResponse504,
    ]
]:
    """Get tafsirs for specific Ayah

     Get list of tafsirs for a specific Ayah.

    Args:
        resource_id (float):
        ayah_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[AyahTafsirsResponse200, AyahTafsirsResponse400, AyahTafsirsResponse401, AyahTafsirsResponse403, AyahTafsirsResponse404, AyahTafsirsResponse422, AyahTafsirsResponse429, AyahTafsirsResponse500, AyahTafsirsResponse502, AyahTafsirsResponse503, AyahTafsirsResponse504]
    """

    return (
        await asyncio_detailed(
            resource_id=resource_id,
            ayah_key=ayah_key,
            client=client,
        )
    ).parsed
