from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.juz_translations_response_200 import JuzTranslationsResponse200
from ...models.juz_translations_response_400 import JuzTranslationsResponse400
from ...models.juz_translations_response_401 import JuzTranslationsResponse401
from ...models.juz_translations_response_403 import JuzTranslationsResponse403
from ...models.juz_translations_response_404 import JuzTranslationsResponse404
from ...models.juz_translations_response_422 import JuzTranslationsResponse422
from ...models.juz_translations_response_429 import JuzTranslationsResponse429
from ...models.juz_translations_response_500 import JuzTranslationsResponse500
from ...models.juz_translations_response_502 import JuzTranslationsResponse502
from ...models.juz_translations_response_503 import JuzTranslationsResponse503
from ...models.juz_translations_response_504 import JuzTranslationsResponse504
from ...types import Response


def _get_kwargs(
    resource_id: float,
    juz_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/translations/{resource_id}/by_juz/{juz_number}".format(
            resource_id=resource_id,
            juz_number=juz_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        JuzTranslationsResponse200,
        JuzTranslationsResponse400,
        JuzTranslationsResponse401,
        JuzTranslationsResponse403,
        JuzTranslationsResponse404,
        JuzTranslationsResponse422,
        JuzTranslationsResponse429,
        JuzTranslationsResponse500,
        JuzTranslationsResponse502,
        JuzTranslationsResponse503,
        JuzTranslationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = JuzTranslationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = JuzTranslationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = JuzTranslationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = JuzTranslationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = JuzTranslationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = JuzTranslationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = JuzTranslationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = JuzTranslationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = JuzTranslationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = JuzTranslationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = JuzTranslationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        JuzTranslationsResponse200,
        JuzTranslationsResponse400,
        JuzTranslationsResponse401,
        JuzTranslationsResponse403,
        JuzTranslationsResponse404,
        JuzTranslationsResponse422,
        JuzTranslationsResponse429,
        JuzTranslationsResponse500,
        JuzTranslationsResponse502,
        JuzTranslationsResponse503,
        JuzTranslationsResponse504,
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
    juz_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        JuzTranslationsResponse200,
        JuzTranslationsResponse400,
        JuzTranslationsResponse401,
        JuzTranslationsResponse403,
        JuzTranslationsResponse404,
        JuzTranslationsResponse422,
        JuzTranslationsResponse429,
        JuzTranslationsResponse500,
        JuzTranslationsResponse502,
        JuzTranslationsResponse503,
        JuzTranslationsResponse504,
    ]
]:
    """Get translations for specific Juz

     Get list of translations for a specific Juz.

    Args:
        resource_id (float):
        juz_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[JuzTranslationsResponse200, JuzTranslationsResponse400, JuzTranslationsResponse401, JuzTranslationsResponse403, JuzTranslationsResponse404, JuzTranslationsResponse422, JuzTranslationsResponse429, JuzTranslationsResponse500, JuzTranslationsResponse502, JuzTranslationsResponse503, JuzTranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        juz_number=juz_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource_id: float,
    juz_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        JuzTranslationsResponse200,
        JuzTranslationsResponse400,
        JuzTranslationsResponse401,
        JuzTranslationsResponse403,
        JuzTranslationsResponse404,
        JuzTranslationsResponse422,
        JuzTranslationsResponse429,
        JuzTranslationsResponse500,
        JuzTranslationsResponse502,
        JuzTranslationsResponse503,
        JuzTranslationsResponse504,
    ]
]:
    """Get translations for specific Juz

     Get list of translations for a specific Juz.

    Args:
        resource_id (float):
        juz_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[JuzTranslationsResponse200, JuzTranslationsResponse400, JuzTranslationsResponse401, JuzTranslationsResponse403, JuzTranslationsResponse404, JuzTranslationsResponse422, JuzTranslationsResponse429, JuzTranslationsResponse500, JuzTranslationsResponse502, JuzTranslationsResponse503, JuzTranslationsResponse504]
    """

    return sync_detailed(
        resource_id=resource_id,
        juz_number=juz_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    resource_id: float,
    juz_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        JuzTranslationsResponse200,
        JuzTranslationsResponse400,
        JuzTranslationsResponse401,
        JuzTranslationsResponse403,
        JuzTranslationsResponse404,
        JuzTranslationsResponse422,
        JuzTranslationsResponse429,
        JuzTranslationsResponse500,
        JuzTranslationsResponse502,
        JuzTranslationsResponse503,
        JuzTranslationsResponse504,
    ]
]:
    """Get translations for specific Juz

     Get list of translations for a specific Juz.

    Args:
        resource_id (float):
        juz_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[JuzTranslationsResponse200, JuzTranslationsResponse400, JuzTranslationsResponse401, JuzTranslationsResponse403, JuzTranslationsResponse404, JuzTranslationsResponse422, JuzTranslationsResponse429, JuzTranslationsResponse500, JuzTranslationsResponse502, JuzTranslationsResponse503, JuzTranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        juz_number=juz_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource_id: float,
    juz_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        JuzTranslationsResponse200,
        JuzTranslationsResponse400,
        JuzTranslationsResponse401,
        JuzTranslationsResponse403,
        JuzTranslationsResponse404,
        JuzTranslationsResponse422,
        JuzTranslationsResponse429,
        JuzTranslationsResponse500,
        JuzTranslationsResponse502,
        JuzTranslationsResponse503,
        JuzTranslationsResponse504,
    ]
]:
    """Get translations for specific Juz

     Get list of translations for a specific Juz.

    Args:
        resource_id (float):
        juz_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[JuzTranslationsResponse200, JuzTranslationsResponse400, JuzTranslationsResponse401, JuzTranslationsResponse403, JuzTranslationsResponse404, JuzTranslationsResponse422, JuzTranslationsResponse429, JuzTranslationsResponse500, JuzTranslationsResponse502, JuzTranslationsResponse503, JuzTranslationsResponse504]
    """

    return (
        await asyncio_detailed(
            resource_id=resource_id,
            juz_number=juz_number,
            client=client,
        )
    ).parsed
