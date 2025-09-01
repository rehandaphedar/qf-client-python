from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ayah_translations_response_200 import AyahTranslationsResponse200
from ...models.ayah_translations_response_400 import AyahTranslationsResponse400
from ...models.ayah_translations_response_401 import AyahTranslationsResponse401
from ...models.ayah_translations_response_403 import AyahTranslationsResponse403
from ...models.ayah_translations_response_404 import AyahTranslationsResponse404
from ...models.ayah_translations_response_422 import AyahTranslationsResponse422
from ...models.ayah_translations_response_429 import AyahTranslationsResponse429
from ...models.ayah_translations_response_500 import AyahTranslationsResponse500
from ...models.ayah_translations_response_502 import AyahTranslationsResponse502
from ...models.ayah_translations_response_503 import AyahTranslationsResponse503
from ...models.ayah_translations_response_504 import AyahTranslationsResponse504
from ...types import Response


def _get_kwargs(
    resource_id: float,
    ayah_key: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/translations/{resource_id}/by_ayah/{ayah_key}".format(
            resource_id=resource_id,
            ayah_key=ayah_key,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        AyahTranslationsResponse200,
        AyahTranslationsResponse400,
        AyahTranslationsResponse401,
        AyahTranslationsResponse403,
        AyahTranslationsResponse404,
        AyahTranslationsResponse422,
        AyahTranslationsResponse429,
        AyahTranslationsResponse500,
        AyahTranslationsResponse502,
        AyahTranslationsResponse503,
        AyahTranslationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = AyahTranslationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = AyahTranslationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = AyahTranslationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = AyahTranslationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = AyahTranslationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = AyahTranslationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = AyahTranslationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = AyahTranslationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = AyahTranslationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = AyahTranslationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = AyahTranslationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        AyahTranslationsResponse200,
        AyahTranslationsResponse400,
        AyahTranslationsResponse401,
        AyahTranslationsResponse403,
        AyahTranslationsResponse404,
        AyahTranslationsResponse422,
        AyahTranslationsResponse429,
        AyahTranslationsResponse500,
        AyahTranslationsResponse502,
        AyahTranslationsResponse503,
        AyahTranslationsResponse504,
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
        AyahTranslationsResponse200,
        AyahTranslationsResponse400,
        AyahTranslationsResponse401,
        AyahTranslationsResponse403,
        AyahTranslationsResponse404,
        AyahTranslationsResponse422,
        AyahTranslationsResponse429,
        AyahTranslationsResponse500,
        AyahTranslationsResponse502,
        AyahTranslationsResponse503,
        AyahTranslationsResponse504,
    ]
]:
    """Get translations for specific Ayah

     Get list of translations for a specific Ayah.

    Args:
        resource_id (float):
        ayah_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[AyahTranslationsResponse200, AyahTranslationsResponse400, AyahTranslationsResponse401, AyahTranslationsResponse403, AyahTranslationsResponse404, AyahTranslationsResponse422, AyahTranslationsResponse429, AyahTranslationsResponse500, AyahTranslationsResponse502, AyahTranslationsResponse503, AyahTranslationsResponse504]]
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
        AyahTranslationsResponse200,
        AyahTranslationsResponse400,
        AyahTranslationsResponse401,
        AyahTranslationsResponse403,
        AyahTranslationsResponse404,
        AyahTranslationsResponse422,
        AyahTranslationsResponse429,
        AyahTranslationsResponse500,
        AyahTranslationsResponse502,
        AyahTranslationsResponse503,
        AyahTranslationsResponse504,
    ]
]:
    """Get translations for specific Ayah

     Get list of translations for a specific Ayah.

    Args:
        resource_id (float):
        ayah_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[AyahTranslationsResponse200, AyahTranslationsResponse400, AyahTranslationsResponse401, AyahTranslationsResponse403, AyahTranslationsResponse404, AyahTranslationsResponse422, AyahTranslationsResponse429, AyahTranslationsResponse500, AyahTranslationsResponse502, AyahTranslationsResponse503, AyahTranslationsResponse504]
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
        AyahTranslationsResponse200,
        AyahTranslationsResponse400,
        AyahTranslationsResponse401,
        AyahTranslationsResponse403,
        AyahTranslationsResponse404,
        AyahTranslationsResponse422,
        AyahTranslationsResponse429,
        AyahTranslationsResponse500,
        AyahTranslationsResponse502,
        AyahTranslationsResponse503,
        AyahTranslationsResponse504,
    ]
]:
    """Get translations for specific Ayah

     Get list of translations for a specific Ayah.

    Args:
        resource_id (float):
        ayah_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[AyahTranslationsResponse200, AyahTranslationsResponse400, AyahTranslationsResponse401, AyahTranslationsResponse403, AyahTranslationsResponse404, AyahTranslationsResponse422, AyahTranslationsResponse429, AyahTranslationsResponse500, AyahTranslationsResponse502, AyahTranslationsResponse503, AyahTranslationsResponse504]]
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
        AyahTranslationsResponse200,
        AyahTranslationsResponse400,
        AyahTranslationsResponse401,
        AyahTranslationsResponse403,
        AyahTranslationsResponse404,
        AyahTranslationsResponse422,
        AyahTranslationsResponse429,
        AyahTranslationsResponse500,
        AyahTranslationsResponse502,
        AyahTranslationsResponse503,
        AyahTranslationsResponse504,
    ]
]:
    """Get translations for specific Ayah

     Get list of translations for a specific Ayah.

    Args:
        resource_id (float):
        ayah_key (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[AyahTranslationsResponse200, AyahTranslationsResponse400, AyahTranslationsResponse401, AyahTranslationsResponse403, AyahTranslationsResponse404, AyahTranslationsResponse422, AyahTranslationsResponse429, AyahTranslationsResponse500, AyahTranslationsResponse502, AyahTranslationsResponse503, AyahTranslationsResponse504]
    """

    return (
        await asyncio_detailed(
            resource_id=resource_id,
            ayah_key=ayah_key,
            client=client,
        )
    ).parsed
