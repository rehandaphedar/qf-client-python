from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.verses_by_chapter_number_response_200 import (
    VersesByChapterNumberResponse200,
)
from ...models.verses_by_chapter_number_response_400 import (
    VersesByChapterNumberResponse400,
)
from ...models.verses_by_chapter_number_response_401 import (
    VersesByChapterNumberResponse401,
)
from ...models.verses_by_chapter_number_response_403 import (
    VersesByChapterNumberResponse403,
)
from ...models.verses_by_chapter_number_response_404 import (
    VersesByChapterNumberResponse404,
)
from ...models.verses_by_chapter_number_response_422 import (
    VersesByChapterNumberResponse422,
)
from ...models.verses_by_chapter_number_response_429 import (
    VersesByChapterNumberResponse429,
)
from ...models.verses_by_chapter_number_response_500 import (
    VersesByChapterNumberResponse500,
)
from ...models.verses_by_chapter_number_response_502 import (
    VersesByChapterNumberResponse502,
)
from ...models.verses_by_chapter_number_response_503 import (
    VersesByChapterNumberResponse503,
)
from ...models.verses_by_chapter_number_response_504 import (
    VersesByChapterNumberResponse504,
)
from ...models.verses_by_chapter_number_words import VersesByChapterNumberWords
from ...types import UNSET, Response, Unset


def _get_kwargs(
    chapter_number: int,
    *,
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByChapterNumberWords] = VersesByChapterNumberWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = 1,
    per_page: Union[Unset, int] = 10,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["language"] = language

    json_words: Union[Unset, str] = UNSET
    if not isinstance(words, Unset):
        json_words = words.value

    params["words"] = json_words

    params["translations"] = translations

    params["audio"] = audio

    params["tafsirs"] = tafsirs

    params["word_fields"] = word_fields

    params["translation_fields"] = translation_fields

    params["fields"] = fields

    params["page"] = page

    params["per_page"] = per_page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/verses/by_chapter/{chapter_number}".format(
            chapter_number=chapter_number,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        VersesByChapterNumberResponse200,
        VersesByChapterNumberResponse400,
        VersesByChapterNumberResponse401,
        VersesByChapterNumberResponse403,
        VersesByChapterNumberResponse404,
        VersesByChapterNumberResponse422,
        VersesByChapterNumberResponse429,
        VersesByChapterNumberResponse500,
        VersesByChapterNumberResponse502,
        VersesByChapterNumberResponse503,
        VersesByChapterNumberResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = VersesByChapterNumberResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = VersesByChapterNumberResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = VersesByChapterNumberResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = VersesByChapterNumberResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = VersesByChapterNumberResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = VersesByChapterNumberResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = VersesByChapterNumberResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = VersesByChapterNumberResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = VersesByChapterNumberResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = VersesByChapterNumberResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = VersesByChapterNumberResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        VersesByChapterNumberResponse200,
        VersesByChapterNumberResponse400,
        VersesByChapterNumberResponse401,
        VersesByChapterNumberResponse403,
        VersesByChapterNumberResponse404,
        VersesByChapterNumberResponse422,
        VersesByChapterNumberResponse429,
        VersesByChapterNumberResponse500,
        VersesByChapterNumberResponse502,
        VersesByChapterNumberResponse503,
        VersesByChapterNumberResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    chapter_number: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByChapterNumberWords] = VersesByChapterNumberWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = 1,
    per_page: Union[Unset, int] = 10,
) -> Response[
    Union[
        VersesByChapterNumberResponse200,
        VersesByChapterNumberResponse400,
        VersesByChapterNumberResponse401,
        VersesByChapterNumberResponse403,
        VersesByChapterNumberResponse404,
        VersesByChapterNumberResponse422,
        VersesByChapterNumberResponse429,
        VersesByChapterNumberResponse500,
        VersesByChapterNumberResponse502,
        VersesByChapterNumberResponse503,
        VersesByChapterNumberResponse504,
    ]
]:
    """By Chapter

     Get list of Verse(s) by Chapter / Surah number.

    Args:
        chapter_number (int):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByChapterNumberWords]):  Default:
            VersesByChapterNumberWords.TRUE.
        translations (Union[Unset, str]):
        audio (Union[Unset, int]):
        tafsirs (Union[Unset, str]):
        word_fields (Union[Unset, str]):
        translation_fields (Union[Unset, str]):
        fields (Union[Unset, str]):
        page (Union[Unset, int]):  Default: 1.
        per_page (Union[Unset, int]):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[VersesByChapterNumberResponse200, VersesByChapterNumberResponse400, VersesByChapterNumberResponse401, VersesByChapterNumberResponse403, VersesByChapterNumberResponse404, VersesByChapterNumberResponse422, VersesByChapterNumberResponse429, VersesByChapterNumberResponse500, VersesByChapterNumberResponse502, VersesByChapterNumberResponse503, VersesByChapterNumberResponse504]]
    """

    kwargs = _get_kwargs(
        chapter_number=chapter_number,
        language=language,
        words=words,
        translations=translations,
        audio=audio,
        tafsirs=tafsirs,
        word_fields=word_fields,
        translation_fields=translation_fields,
        fields=fields,
        page=page,
        per_page=per_page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    chapter_number: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByChapterNumberWords] = VersesByChapterNumberWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = 1,
    per_page: Union[Unset, int] = 10,
) -> Optional[
    Union[
        VersesByChapterNumberResponse200,
        VersesByChapterNumberResponse400,
        VersesByChapterNumberResponse401,
        VersesByChapterNumberResponse403,
        VersesByChapterNumberResponse404,
        VersesByChapterNumberResponse422,
        VersesByChapterNumberResponse429,
        VersesByChapterNumberResponse500,
        VersesByChapterNumberResponse502,
        VersesByChapterNumberResponse503,
        VersesByChapterNumberResponse504,
    ]
]:
    """By Chapter

     Get list of Verse(s) by Chapter / Surah number.

    Args:
        chapter_number (int):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByChapterNumberWords]):  Default:
            VersesByChapterNumberWords.TRUE.
        translations (Union[Unset, str]):
        audio (Union[Unset, int]):
        tafsirs (Union[Unset, str]):
        word_fields (Union[Unset, str]):
        translation_fields (Union[Unset, str]):
        fields (Union[Unset, str]):
        page (Union[Unset, int]):  Default: 1.
        per_page (Union[Unset, int]):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[VersesByChapterNumberResponse200, VersesByChapterNumberResponse400, VersesByChapterNumberResponse401, VersesByChapterNumberResponse403, VersesByChapterNumberResponse404, VersesByChapterNumberResponse422, VersesByChapterNumberResponse429, VersesByChapterNumberResponse500, VersesByChapterNumberResponse502, VersesByChapterNumberResponse503, VersesByChapterNumberResponse504]
    """

    return sync_detailed(
        chapter_number=chapter_number,
        client=client,
        language=language,
        words=words,
        translations=translations,
        audio=audio,
        tafsirs=tafsirs,
        word_fields=word_fields,
        translation_fields=translation_fields,
        fields=fields,
        page=page,
        per_page=per_page,
    ).parsed


async def asyncio_detailed(
    chapter_number: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByChapterNumberWords] = VersesByChapterNumberWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = 1,
    per_page: Union[Unset, int] = 10,
) -> Response[
    Union[
        VersesByChapterNumberResponse200,
        VersesByChapterNumberResponse400,
        VersesByChapterNumberResponse401,
        VersesByChapterNumberResponse403,
        VersesByChapterNumberResponse404,
        VersesByChapterNumberResponse422,
        VersesByChapterNumberResponse429,
        VersesByChapterNumberResponse500,
        VersesByChapterNumberResponse502,
        VersesByChapterNumberResponse503,
        VersesByChapterNumberResponse504,
    ]
]:
    """By Chapter

     Get list of Verse(s) by Chapter / Surah number.

    Args:
        chapter_number (int):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByChapterNumberWords]):  Default:
            VersesByChapterNumberWords.TRUE.
        translations (Union[Unset, str]):
        audio (Union[Unset, int]):
        tafsirs (Union[Unset, str]):
        word_fields (Union[Unset, str]):
        translation_fields (Union[Unset, str]):
        fields (Union[Unset, str]):
        page (Union[Unset, int]):  Default: 1.
        per_page (Union[Unset, int]):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[VersesByChapterNumberResponse200, VersesByChapterNumberResponse400, VersesByChapterNumberResponse401, VersesByChapterNumberResponse403, VersesByChapterNumberResponse404, VersesByChapterNumberResponse422, VersesByChapterNumberResponse429, VersesByChapterNumberResponse500, VersesByChapterNumberResponse502, VersesByChapterNumberResponse503, VersesByChapterNumberResponse504]]
    """

    kwargs = _get_kwargs(
        chapter_number=chapter_number,
        language=language,
        words=words,
        translations=translations,
        audio=audio,
        tafsirs=tafsirs,
        word_fields=word_fields,
        translation_fields=translation_fields,
        fields=fields,
        page=page,
        per_page=per_page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    chapter_number: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByChapterNumberWords] = VersesByChapterNumberWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
    page: Union[Unset, int] = 1,
    per_page: Union[Unset, int] = 10,
) -> Optional[
    Union[
        VersesByChapterNumberResponse200,
        VersesByChapterNumberResponse400,
        VersesByChapterNumberResponse401,
        VersesByChapterNumberResponse403,
        VersesByChapterNumberResponse404,
        VersesByChapterNumberResponse422,
        VersesByChapterNumberResponse429,
        VersesByChapterNumberResponse500,
        VersesByChapterNumberResponse502,
        VersesByChapterNumberResponse503,
        VersesByChapterNumberResponse504,
    ]
]:
    """By Chapter

     Get list of Verse(s) by Chapter / Surah number.

    Args:
        chapter_number (int):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByChapterNumberWords]):  Default:
            VersesByChapterNumberWords.TRUE.
        translations (Union[Unset, str]):
        audio (Union[Unset, int]):
        tafsirs (Union[Unset, str]):
        word_fields (Union[Unset, str]):
        translation_fields (Union[Unset, str]):
        fields (Union[Unset, str]):
        page (Union[Unset, int]):  Default: 1.
        per_page (Union[Unset, int]):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[VersesByChapterNumberResponse200, VersesByChapterNumberResponse400, VersesByChapterNumberResponse401, VersesByChapterNumberResponse403, VersesByChapterNumberResponse404, VersesByChapterNumberResponse422, VersesByChapterNumberResponse429, VersesByChapterNumberResponse500, VersesByChapterNumberResponse502, VersesByChapterNumberResponse503, VersesByChapterNumberResponse504]
    """

    return (
        await asyncio_detailed(
            chapter_number=chapter_number,
            client=client,
            language=language,
            words=words,
            translations=translations,
            audio=audio,
            tafsirs=tafsirs,
            word_fields=word_fields,
            translation_fields=translation_fields,
            fields=fields,
            page=page,
            per_page=per_page,
        )
    ).parsed
