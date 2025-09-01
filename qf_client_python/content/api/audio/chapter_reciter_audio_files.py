from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.chapter_reciter_audio_files_response_200 import (
    ChapterReciterAudioFilesResponse200,
)
from ...models.chapter_reciter_audio_files_response_400 import (
    ChapterReciterAudioFilesResponse400,
)
from ...models.chapter_reciter_audio_files_response_401 import (
    ChapterReciterAudioFilesResponse401,
)
from ...models.chapter_reciter_audio_files_response_403 import (
    ChapterReciterAudioFilesResponse403,
)
from ...models.chapter_reciter_audio_files_response_404 import (
    ChapterReciterAudioFilesResponse404,
)
from ...models.chapter_reciter_audio_files_response_422 import (
    ChapterReciterAudioFilesResponse422,
)
from ...models.chapter_reciter_audio_files_response_429 import (
    ChapterReciterAudioFilesResponse429,
)
from ...models.chapter_reciter_audio_files_response_500 import (
    ChapterReciterAudioFilesResponse500,
)
from ...models.chapter_reciter_audio_files_response_502 import (
    ChapterReciterAudioFilesResponse502,
)
from ...models.chapter_reciter_audio_files_response_503 import (
    ChapterReciterAudioFilesResponse503,
)
from ...models.chapter_reciter_audio_files_response_504 import (
    ChapterReciterAudioFilesResponse504,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: float,
    *,
    language: Union[Unset, str] = "en",
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["language"] = language

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/chapter_recitations/{id}".format(
            id=id,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        ChapterReciterAudioFilesResponse200,
        ChapterReciterAudioFilesResponse400,
        ChapterReciterAudioFilesResponse401,
        ChapterReciterAudioFilesResponse403,
        ChapterReciterAudioFilesResponse404,
        ChapterReciterAudioFilesResponse422,
        ChapterReciterAudioFilesResponse429,
        ChapterReciterAudioFilesResponse500,
        ChapterReciterAudioFilesResponse502,
        ChapterReciterAudioFilesResponse503,
        ChapterReciterAudioFilesResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = ChapterReciterAudioFilesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ChapterReciterAudioFilesResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ChapterReciterAudioFilesResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ChapterReciterAudioFilesResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ChapterReciterAudioFilesResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ChapterReciterAudioFilesResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ChapterReciterAudioFilesResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ChapterReciterAudioFilesResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = ChapterReciterAudioFilesResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ChapterReciterAudioFilesResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = ChapterReciterAudioFilesResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        ChapterReciterAudioFilesResponse200,
        ChapterReciterAudioFilesResponse400,
        ChapterReciterAudioFilesResponse401,
        ChapterReciterAudioFilesResponse403,
        ChapterReciterAudioFilesResponse404,
        ChapterReciterAudioFilesResponse422,
        ChapterReciterAudioFilesResponse429,
        ChapterReciterAudioFilesResponse500,
        ChapterReciterAudioFilesResponse502,
        ChapterReciterAudioFilesResponse503,
        ChapterReciterAudioFilesResponse504,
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
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Response[
    Union[
        ChapterReciterAudioFilesResponse200,
        ChapterReciterAudioFilesResponse400,
        ChapterReciterAudioFilesResponse401,
        ChapterReciterAudioFilesResponse403,
        ChapterReciterAudioFilesResponse404,
        ChapterReciterAudioFilesResponse422,
        ChapterReciterAudioFilesResponse429,
        ChapterReciterAudioFilesResponse500,
        ChapterReciterAudioFilesResponse502,
        ChapterReciterAudioFilesResponse503,
        ChapterReciterAudioFilesResponse504,
    ]
]:
    """List of all chapter audio files of a reciter

     Get list of chapters' audio files of a reciter

    Args:
        id (float):
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterReciterAudioFilesResponse200, ChapterReciterAudioFilesResponse400, ChapterReciterAudioFilesResponse401, ChapterReciterAudioFilesResponse403, ChapterReciterAudioFilesResponse404, ChapterReciterAudioFilesResponse422, ChapterReciterAudioFilesResponse429, ChapterReciterAudioFilesResponse500, ChapterReciterAudioFilesResponse502, ChapterReciterAudioFilesResponse503, ChapterReciterAudioFilesResponse504]]
    """

    kwargs = _get_kwargs(
        id=id,
        language=language,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: float,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Optional[
    Union[
        ChapterReciterAudioFilesResponse200,
        ChapterReciterAudioFilesResponse400,
        ChapterReciterAudioFilesResponse401,
        ChapterReciterAudioFilesResponse403,
        ChapterReciterAudioFilesResponse404,
        ChapterReciterAudioFilesResponse422,
        ChapterReciterAudioFilesResponse429,
        ChapterReciterAudioFilesResponse500,
        ChapterReciterAudioFilesResponse502,
        ChapterReciterAudioFilesResponse503,
        ChapterReciterAudioFilesResponse504,
    ]
]:
    """List of all chapter audio files of a reciter

     Get list of chapters' audio files of a reciter

    Args:
        id (float):
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterReciterAudioFilesResponse200, ChapterReciterAudioFilesResponse400, ChapterReciterAudioFilesResponse401, ChapterReciterAudioFilesResponse403, ChapterReciterAudioFilesResponse404, ChapterReciterAudioFilesResponse422, ChapterReciterAudioFilesResponse429, ChapterReciterAudioFilesResponse500, ChapterReciterAudioFilesResponse502, ChapterReciterAudioFilesResponse503, ChapterReciterAudioFilesResponse504]
    """

    return sync_detailed(
        id=id,
        client=client,
        language=language,
    ).parsed


async def asyncio_detailed(
    id: float,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Response[
    Union[
        ChapterReciterAudioFilesResponse200,
        ChapterReciterAudioFilesResponse400,
        ChapterReciterAudioFilesResponse401,
        ChapterReciterAudioFilesResponse403,
        ChapterReciterAudioFilesResponse404,
        ChapterReciterAudioFilesResponse422,
        ChapterReciterAudioFilesResponse429,
        ChapterReciterAudioFilesResponse500,
        ChapterReciterAudioFilesResponse502,
        ChapterReciterAudioFilesResponse503,
        ChapterReciterAudioFilesResponse504,
    ]
]:
    """List of all chapter audio files of a reciter

     Get list of chapters' audio files of a reciter

    Args:
        id (float):
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[ChapterReciterAudioFilesResponse200, ChapterReciterAudioFilesResponse400, ChapterReciterAudioFilesResponse401, ChapterReciterAudioFilesResponse403, ChapterReciterAudioFilesResponse404, ChapterReciterAudioFilesResponse422, ChapterReciterAudioFilesResponse429, ChapterReciterAudioFilesResponse500, ChapterReciterAudioFilesResponse502, ChapterReciterAudioFilesResponse503, ChapterReciterAudioFilesResponse504]]
    """

    kwargs = _get_kwargs(
        id=id,
        language=language,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: float,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
) -> Optional[
    Union[
        ChapterReciterAudioFilesResponse200,
        ChapterReciterAudioFilesResponse400,
        ChapterReciterAudioFilesResponse401,
        ChapterReciterAudioFilesResponse403,
        ChapterReciterAudioFilesResponse404,
        ChapterReciterAudioFilesResponse422,
        ChapterReciterAudioFilesResponse429,
        ChapterReciterAudioFilesResponse500,
        ChapterReciterAudioFilesResponse502,
        ChapterReciterAudioFilesResponse503,
        ChapterReciterAudioFilesResponse504,
    ]
]:
    """List of all chapter audio files of a reciter

     Get list of chapters' audio files of a reciter

    Args:
        id (float):
        language (Union[Unset, str]):  Default: 'en'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[ChapterReciterAudioFilesResponse200, ChapterReciterAudioFilesResponse400, ChapterReciterAudioFilesResponse401, ChapterReciterAudioFilesResponse403, ChapterReciterAudioFilesResponse404, ChapterReciterAudioFilesResponse422, ChapterReciterAudioFilesResponse429, ChapterReciterAudioFilesResponse500, ChapterReciterAudioFilesResponse502, ChapterReciterAudioFilesResponse503, ChapterReciterAudioFilesResponse504]
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            language=language,
        )
    ).parsed
