from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.chapter_reciter_audio_file_response_200 import (
    ChapterReciterAudioFileResponse200,
)
from ...models.chapter_reciter_audio_file_response_400 import (
    ChapterReciterAudioFileResponse400,
)
from ...models.chapter_reciter_audio_file_response_401 import (
    ChapterReciterAudioFileResponse401,
)
from ...models.chapter_reciter_audio_file_response_403 import (
    ChapterReciterAudioFileResponse403,
)
from ...models.chapter_reciter_audio_file_response_404 import (
    ChapterReciterAudioFileResponse404,
)
from ...models.chapter_reciter_audio_file_response_422 import (
    ChapterReciterAudioFileResponse422,
)
from ...models.chapter_reciter_audio_file_response_429 import (
    ChapterReciterAudioFileResponse429,
)
from ...models.chapter_reciter_audio_file_response_500 import (
    ChapterReciterAudioFileResponse500,
)
from ...models.chapter_reciter_audio_file_response_502 import (
    ChapterReciterAudioFileResponse502,
)
from ...models.chapter_reciter_audio_file_response_503 import (
    ChapterReciterAudioFileResponse503,
)
from ...models.chapter_reciter_audio_file_response_504 import (
    ChapterReciterAudioFileResponse504,
)
from ...types import Response


def _get_kwargs(
    id: float,
    chapter_number: float,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/chapter_recitations/{id}/{chapter_number}".format(
            id=id,
            chapter_number=chapter_number,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        ChapterReciterAudioFileResponse200,
        ChapterReciterAudioFileResponse400,
        ChapterReciterAudioFileResponse401,
        ChapterReciterAudioFileResponse403,
        ChapterReciterAudioFileResponse404,
        ChapterReciterAudioFileResponse422,
        ChapterReciterAudioFileResponse429,
        ChapterReciterAudioFileResponse500,
        ChapterReciterAudioFileResponse502,
        ChapterReciterAudioFileResponse503,
        ChapterReciterAudioFileResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = ChapterReciterAudioFileResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ChapterReciterAudioFileResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ChapterReciterAudioFileResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ChapterReciterAudioFileResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ChapterReciterAudioFileResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ChapterReciterAudioFileResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ChapterReciterAudioFileResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ChapterReciterAudioFileResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = ChapterReciterAudioFileResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ChapterReciterAudioFileResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ChapterReciterAudioFileResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        ChapterReciterAudioFileResponse200,
        ChapterReciterAudioFileResponse400,
        ChapterReciterAudioFileResponse401,
        ChapterReciterAudioFileResponse403,
        ChapterReciterAudioFileResponse404,
        ChapterReciterAudioFileResponse422,
        ChapterReciterAudioFileResponse429,
        ChapterReciterAudioFileResponse500,
        ChapterReciterAudioFileResponse502,
        ChapterReciterAudioFileResponse503,
        ChapterReciterAudioFileResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: float,
    chapter_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        ChapterReciterAudioFileResponse200,
        ChapterReciterAudioFileResponse400,
        ChapterReciterAudioFileResponse401,
        ChapterReciterAudioFileResponse403,
        ChapterReciterAudioFileResponse404,
        ChapterReciterAudioFileResponse422,
        ChapterReciterAudioFileResponse429,
        ChapterReciterAudioFileResponse500,
        ChapterReciterAudioFileResponse502,
        ChapterReciterAudioFileResponse503,
        ChapterReciterAudioFileResponse504,
    ]
]:
    """Get chapter's audio file of a reciter

     Get chapter's audio file of a reciter

    Args:
        id (float):
        chapter_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterReciterAudioFileResponse200, ChapterReciterAudioFileResponse400, ChapterReciterAudioFileResponse401, ChapterReciterAudioFileResponse403, ChapterReciterAudioFileResponse404, ChapterReciterAudioFileResponse422, ChapterReciterAudioFileResponse429, ChapterReciterAudioFileResponse500, ChapterReciterAudioFileResponse502, ChapterReciterAudioFileResponse503, ChapterReciterAudioFileResponse504]]
    """

    kwargs = _get_kwargs(
        id=id,
        chapter_number=chapter_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: float,
    chapter_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        ChapterReciterAudioFileResponse200,
        ChapterReciterAudioFileResponse400,
        ChapterReciterAudioFileResponse401,
        ChapterReciterAudioFileResponse403,
        ChapterReciterAudioFileResponse404,
        ChapterReciterAudioFileResponse422,
        ChapterReciterAudioFileResponse429,
        ChapterReciterAudioFileResponse500,
        ChapterReciterAudioFileResponse502,
        ChapterReciterAudioFileResponse503,
        ChapterReciterAudioFileResponse504,
    ]
]:
    """Get chapter's audio file of a reciter

     Get chapter's audio file of a reciter

    Args:
        id (float):
        chapter_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterReciterAudioFileResponse200, ChapterReciterAudioFileResponse400, ChapterReciterAudioFileResponse401, ChapterReciterAudioFileResponse403, ChapterReciterAudioFileResponse404, ChapterReciterAudioFileResponse422, ChapterReciterAudioFileResponse429, ChapterReciterAudioFileResponse500, ChapterReciterAudioFileResponse502, ChapterReciterAudioFileResponse503, ChapterReciterAudioFileResponse504]
    """

    return sync_detailed(
        id=id,
        chapter_number=chapter_number,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: float,
    chapter_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[
    Union[
        ChapterReciterAudioFileResponse200,
        ChapterReciterAudioFileResponse400,
        ChapterReciterAudioFileResponse401,
        ChapterReciterAudioFileResponse403,
        ChapterReciterAudioFileResponse404,
        ChapterReciterAudioFileResponse422,
        ChapterReciterAudioFileResponse429,
        ChapterReciterAudioFileResponse500,
        ChapterReciterAudioFileResponse502,
        ChapterReciterAudioFileResponse503,
        ChapterReciterAudioFileResponse504,
    ]
]:
    """Get chapter's audio file of a reciter

     Get chapter's audio file of a reciter

    Args:
        id (float):
        chapter_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterReciterAudioFileResponse200, ChapterReciterAudioFileResponse400, ChapterReciterAudioFileResponse401, ChapterReciterAudioFileResponse403, ChapterReciterAudioFileResponse404, ChapterReciterAudioFileResponse422, ChapterReciterAudioFileResponse429, ChapterReciterAudioFileResponse500, ChapterReciterAudioFileResponse502, ChapterReciterAudioFileResponse503, ChapterReciterAudioFileResponse504]]
    """

    kwargs = _get_kwargs(
        id=id,
        chapter_number=chapter_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: float,
    chapter_number: float,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[
    Union[
        ChapterReciterAudioFileResponse200,
        ChapterReciterAudioFileResponse400,
        ChapterReciterAudioFileResponse401,
        ChapterReciterAudioFileResponse403,
        ChapterReciterAudioFileResponse404,
        ChapterReciterAudioFileResponse422,
        ChapterReciterAudioFileResponse429,
        ChapterReciterAudioFileResponse500,
        ChapterReciterAudioFileResponse502,
        ChapterReciterAudioFileResponse503,
        ChapterReciterAudioFileResponse504,
    ]
]:
    """Get chapter's audio file of a reciter

     Get chapter's audio file of a reciter

    Args:
        id (float):
        chapter_number (float):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterReciterAudioFileResponse200, ChapterReciterAudioFileResponse400, ChapterReciterAudioFileResponse401, ChapterReciterAudioFileResponse403, ChapterReciterAudioFileResponse404, ChapterReciterAudioFileResponse422, ChapterReciterAudioFileResponse429, ChapterReciterAudioFileResponse500, ChapterReciterAudioFileResponse502, ChapterReciterAudioFileResponse503, ChapterReciterAudioFileResponse504]
    """

    return (
        await asyncio_detailed(
            id=id,
            chapter_number=chapter_number,
            client=client,
        )
    ).parsed
