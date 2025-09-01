from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.chapter_translations_response_200 import ChapterTranslationsResponse200
from ...models.chapter_translations_response_400 import ChapterTranslationsResponse400
from ...models.chapter_translations_response_401 import ChapterTranslationsResponse401
from ...models.chapter_translations_response_403 import ChapterTranslationsResponse403
from ...models.chapter_translations_response_404 import ChapterTranslationsResponse404
from ...models.chapter_translations_response_422 import ChapterTranslationsResponse422
from ...models.chapter_translations_response_429 import ChapterTranslationsResponse429
from ...models.chapter_translations_response_500 import ChapterTranslationsResponse500
from ...models.chapter_translations_response_502 import ChapterTranslationsResponse502
from ...models.chapter_translations_response_503 import ChapterTranslationsResponse503
from ...models.chapter_translations_response_504 import ChapterTranslationsResponse504
from ...types import Response


def _get_kwargs(
    resource_id: float,
    chapter_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/translations/{resource_id}/by_chapter/{chapter_number}".format(
            resource_id=resource_id,
            chapter_number=chapter_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        ChapterTranslationsResponse200,
        ChapterTranslationsResponse400,
        ChapterTranslationsResponse401,
        ChapterTranslationsResponse403,
        ChapterTranslationsResponse404,
        ChapterTranslationsResponse422,
        ChapterTranslationsResponse429,
        ChapterTranslationsResponse500,
        ChapterTranslationsResponse502,
        ChapterTranslationsResponse503,
        ChapterTranslationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = ChapterTranslationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ChapterTranslationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ChapterTranslationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ChapterTranslationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ChapterTranslationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ChapterTranslationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ChapterTranslationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ChapterTranslationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = ChapterTranslationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ChapterTranslationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ChapterTranslationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        ChapterTranslationsResponse200,
        ChapterTranslationsResponse400,
        ChapterTranslationsResponse401,
        ChapterTranslationsResponse403,
        ChapterTranslationsResponse404,
        ChapterTranslationsResponse422,
        ChapterTranslationsResponse429,
        ChapterTranslationsResponse500,
        ChapterTranslationsResponse502,
        ChapterTranslationsResponse503,
        ChapterTranslationsResponse504,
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
    chapter_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        ChapterTranslationsResponse200,
        ChapterTranslationsResponse400,
        ChapterTranslationsResponse401,
        ChapterTranslationsResponse403,
        ChapterTranslationsResponse404,
        ChapterTranslationsResponse422,
        ChapterTranslationsResponse429,
        ChapterTranslationsResponse500,
        ChapterTranslationsResponse502,
        ChapterTranslationsResponse503,
        ChapterTranslationsResponse504,
    ]
]:
    """Get translations for specific Surah

     Get list of translations for a specific Surah.

    Args:
        resource_id (float):
        chapter_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterTranslationsResponse200, ChapterTranslationsResponse400, ChapterTranslationsResponse401, ChapterTranslationsResponse403, ChapterTranslationsResponse404, ChapterTranslationsResponse422, ChapterTranslationsResponse429, ChapterTranslationsResponse500, ChapterTranslationsResponse502, ChapterTranslationsResponse503, ChapterTranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        chapter_number=chapter_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    resource_id: float,
    chapter_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        ChapterTranslationsResponse200,
        ChapterTranslationsResponse400,
        ChapterTranslationsResponse401,
        ChapterTranslationsResponse403,
        ChapterTranslationsResponse404,
        ChapterTranslationsResponse422,
        ChapterTranslationsResponse429,
        ChapterTranslationsResponse500,
        ChapterTranslationsResponse502,
        ChapterTranslationsResponse503,
        ChapterTranslationsResponse504,
    ]
]:
    """Get translations for specific Surah

     Get list of translations for a specific Surah.

    Args:
        resource_id (float):
        chapter_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterTranslationsResponse200, ChapterTranslationsResponse400, ChapterTranslationsResponse401, ChapterTranslationsResponse403, ChapterTranslationsResponse404, ChapterTranslationsResponse422, ChapterTranslationsResponse429, ChapterTranslationsResponse500, ChapterTranslationsResponse502, ChapterTranslationsResponse503, ChapterTranslationsResponse504]
    """

    return sync_detailed(
        resource_id=resource_id,
        chapter_number=chapter_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    resource_id: float,
    chapter_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        ChapterTranslationsResponse200,
        ChapterTranslationsResponse400,
        ChapterTranslationsResponse401,
        ChapterTranslationsResponse403,
        ChapterTranslationsResponse404,
        ChapterTranslationsResponse422,
        ChapterTranslationsResponse429,
        ChapterTranslationsResponse500,
        ChapterTranslationsResponse502,
        ChapterTranslationsResponse503,
        ChapterTranslationsResponse504,
    ]
]:
    """Get translations for specific Surah

     Get list of translations for a specific Surah.

    Args:
        resource_id (float):
        chapter_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterTranslationsResponse200, ChapterTranslationsResponse400, ChapterTranslationsResponse401, ChapterTranslationsResponse403, ChapterTranslationsResponse404, ChapterTranslationsResponse422, ChapterTranslationsResponse429, ChapterTranslationsResponse500, ChapterTranslationsResponse502, ChapterTranslationsResponse503, ChapterTranslationsResponse504]]
    """

    kwargs = _get_kwargs(
        resource_id=resource_id,
        chapter_number=chapter_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    resource_id: float,
    chapter_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        ChapterTranslationsResponse200,
        ChapterTranslationsResponse400,
        ChapterTranslationsResponse401,
        ChapterTranslationsResponse403,
        ChapterTranslationsResponse404,
        ChapterTranslationsResponse422,
        ChapterTranslationsResponse429,
        ChapterTranslationsResponse500,
        ChapterTranslationsResponse502,
        ChapterTranslationsResponse503,
        ChapterTranslationsResponse504,
    ]
]:
    """Get translations for specific Surah

     Get list of translations for a specific Surah.

    Args:
        resource_id (float):
        chapter_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterTranslationsResponse200, ChapterTranslationsResponse400, ChapterTranslationsResponse401, ChapterTranslationsResponse403, ChapterTranslationsResponse404, ChapterTranslationsResponse422, ChapterTranslationsResponse429, ChapterTranslationsResponse500, ChapterTranslationsResponse502, ChapterTranslationsResponse503, ChapterTranslationsResponse504]
    """

    return (
        await asyncio_detailed(
            resource_id=resource_id,
            chapter_number=chapter_number,
            client=client,
        )
    ).parsed
