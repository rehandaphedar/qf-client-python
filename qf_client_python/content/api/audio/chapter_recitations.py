from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.chapter_recitations_response_200 import ChapterRecitationsResponse200
from ...models.chapter_recitations_response_400 import ChapterRecitationsResponse400
from ...models.chapter_recitations_response_401 import ChapterRecitationsResponse401
from ...models.chapter_recitations_response_403 import ChapterRecitationsResponse403
from ...models.chapter_recitations_response_404 import ChapterRecitationsResponse404
from ...models.chapter_recitations_response_422 import ChapterRecitationsResponse422
from ...models.chapter_recitations_response_429 import ChapterRecitationsResponse429
from ...models.chapter_recitations_response_500 import ChapterRecitationsResponse500
from ...models.chapter_recitations_response_502 import ChapterRecitationsResponse502
from ...models.chapter_recitations_response_503 import ChapterRecitationsResponse503
from ...models.chapter_recitations_response_504 import ChapterRecitationsResponse504
from ...types import Response


def _get_kwargs(
    recitation_id: float,
    chapter_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/recitations/{recitation_id}/by_chapter/{chapter_number}".format(
            recitation_id=recitation_id,
            chapter_number=chapter_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        ChapterRecitationsResponse200,
        ChapterRecitationsResponse400,
        ChapterRecitationsResponse401,
        ChapterRecitationsResponse403,
        ChapterRecitationsResponse404,
        ChapterRecitationsResponse422,
        ChapterRecitationsResponse429,
        ChapterRecitationsResponse500,
        ChapterRecitationsResponse502,
        ChapterRecitationsResponse503,
        ChapterRecitationsResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = ChapterRecitationsResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ChapterRecitationsResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ChapterRecitationsResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ChapterRecitationsResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ChapterRecitationsResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ChapterRecitationsResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ChapterRecitationsResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ChapterRecitationsResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = ChapterRecitationsResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ChapterRecitationsResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ChapterRecitationsResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        ChapterRecitationsResponse200,
        ChapterRecitationsResponse400,
        ChapterRecitationsResponse401,
        ChapterRecitationsResponse403,
        ChapterRecitationsResponse404,
        ChapterRecitationsResponse422,
        ChapterRecitationsResponse429,
        ChapterRecitationsResponse500,
        ChapterRecitationsResponse502,
        ChapterRecitationsResponse503,
        ChapterRecitationsResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    recitation_id: float,
    chapter_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        ChapterRecitationsResponse200,
        ChapterRecitationsResponse400,
        ChapterRecitationsResponse401,
        ChapterRecitationsResponse403,
        ChapterRecitationsResponse404,
        ChapterRecitationsResponse422,
        ChapterRecitationsResponse429,
        ChapterRecitationsResponse500,
        ChapterRecitationsResponse502,
        ChapterRecitationsResponse503,
        ChapterRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Surah

     Get list of ayah AudioFile for a Surah.

    Args:
        recitation_id (float):
        chapter_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterRecitationsResponse200, ChapterRecitationsResponse400, ChapterRecitationsResponse401, ChapterRecitationsResponse403, ChapterRecitationsResponse404, ChapterRecitationsResponse422, ChapterRecitationsResponse429, ChapterRecitationsResponse500, ChapterRecitationsResponse502, ChapterRecitationsResponse503, ChapterRecitationsResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        chapter_number=chapter_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    recitation_id: float,
    chapter_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        ChapterRecitationsResponse200,
        ChapterRecitationsResponse400,
        ChapterRecitationsResponse401,
        ChapterRecitationsResponse403,
        ChapterRecitationsResponse404,
        ChapterRecitationsResponse422,
        ChapterRecitationsResponse429,
        ChapterRecitationsResponse500,
        ChapterRecitationsResponse502,
        ChapterRecitationsResponse503,
        ChapterRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Surah

     Get list of ayah AudioFile for a Surah.

    Args:
        recitation_id (float):
        chapter_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterRecitationsResponse200, ChapterRecitationsResponse400, ChapterRecitationsResponse401, ChapterRecitationsResponse403, ChapterRecitationsResponse404, ChapterRecitationsResponse422, ChapterRecitationsResponse429, ChapterRecitationsResponse500, ChapterRecitationsResponse502, ChapterRecitationsResponse503, ChapterRecitationsResponse504]
    """

    return sync_detailed(
        recitation_id=recitation_id,
        chapter_number=chapter_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    recitation_id: float,
    chapter_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        ChapterRecitationsResponse200,
        ChapterRecitationsResponse400,
        ChapterRecitationsResponse401,
        ChapterRecitationsResponse403,
        ChapterRecitationsResponse404,
        ChapterRecitationsResponse422,
        ChapterRecitationsResponse429,
        ChapterRecitationsResponse500,
        ChapterRecitationsResponse502,
        ChapterRecitationsResponse503,
        ChapterRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Surah

     Get list of ayah AudioFile for a Surah.

    Args:
        recitation_id (float):
        chapter_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterRecitationsResponse200, ChapterRecitationsResponse400, ChapterRecitationsResponse401, ChapterRecitationsResponse403, ChapterRecitationsResponse404, ChapterRecitationsResponse422, ChapterRecitationsResponse429, ChapterRecitationsResponse500, ChapterRecitationsResponse502, ChapterRecitationsResponse503, ChapterRecitationsResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        chapter_number=chapter_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    recitation_id: float,
    chapter_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        ChapterRecitationsResponse200,
        ChapterRecitationsResponse400,
        ChapterRecitationsResponse401,
        ChapterRecitationsResponse403,
        ChapterRecitationsResponse404,
        ChapterRecitationsResponse422,
        ChapterRecitationsResponse429,
        ChapterRecitationsResponse500,
        ChapterRecitationsResponse502,
        ChapterRecitationsResponse503,
        ChapterRecitationsResponse504,
    ]
]:
    """Get Ayah recitations for specific Surah

     Get list of ayah AudioFile for a Surah.

    Args:
        recitation_id (float):
        chapter_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterRecitationsResponse200, ChapterRecitationsResponse400, ChapterRecitationsResponse401, ChapterRecitationsResponse403, ChapterRecitationsResponse404, ChapterRecitationsResponse422, ChapterRecitationsResponse429, ChapterRecitationsResponse500, ChapterRecitationsResponse502, ChapterRecitationsResponse503, ChapterRecitationsResponse504]
    """

    return (
        await asyncio_detailed(
            recitation_id=recitation_id,
            chapter_number=chapter_number,
            client=client,
        )
    ).parsed
