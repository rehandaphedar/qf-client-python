from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.verses_by_verse_key_response_200 import VersesByVerseKeyResponse200
from ...models.verses_by_verse_key_response_400 import VersesByVerseKeyResponse400
from ...models.verses_by_verse_key_response_401 import VersesByVerseKeyResponse401
from ...models.verses_by_verse_key_response_403 import VersesByVerseKeyResponse403
from ...models.verses_by_verse_key_response_404 import VersesByVerseKeyResponse404
from ...models.verses_by_verse_key_response_422 import VersesByVerseKeyResponse422
from ...models.verses_by_verse_key_response_429 import VersesByVerseKeyResponse429
from ...models.verses_by_verse_key_response_500 import VersesByVerseKeyResponse500
from ...models.verses_by_verse_key_response_502 import VersesByVerseKeyResponse502
from ...models.verses_by_verse_key_response_503 import VersesByVerseKeyResponse503
from ...models.verses_by_verse_key_response_504 import VersesByVerseKeyResponse504
from ...models.verses_by_verse_key_words import VersesByVerseKeyWords
from ...types import UNSET, Response, Unset


def _get_kwargs(
    verse_key: str,
    *,
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByVerseKeyWords] = VersesByVerseKeyWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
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

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/verses/by_key/{verse_key}".format(
            verse_key=verse_key,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        VersesByVerseKeyResponse200,
        VersesByVerseKeyResponse400,
        VersesByVerseKeyResponse401,
        VersesByVerseKeyResponse403,
        VersesByVerseKeyResponse404,
        VersesByVerseKeyResponse422,
        VersesByVerseKeyResponse429,
        VersesByVerseKeyResponse500,
        VersesByVerseKeyResponse502,
        VersesByVerseKeyResponse503,
        VersesByVerseKeyResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = VersesByVerseKeyResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = VersesByVerseKeyResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = VersesByVerseKeyResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = VersesByVerseKeyResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = VersesByVerseKeyResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = VersesByVerseKeyResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = VersesByVerseKeyResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = VersesByVerseKeyResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = VersesByVerseKeyResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = VersesByVerseKeyResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = VersesByVerseKeyResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        VersesByVerseKeyResponse200,
        VersesByVerseKeyResponse400,
        VersesByVerseKeyResponse401,
        VersesByVerseKeyResponse403,
        VersesByVerseKeyResponse404,
        VersesByVerseKeyResponse422,
        VersesByVerseKeyResponse429,
        VersesByVerseKeyResponse500,
        VersesByVerseKeyResponse502,
        VersesByVerseKeyResponse503,
        VersesByVerseKeyResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    verse_key: str,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByVerseKeyWords] = VersesByVerseKeyWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        VersesByVerseKeyResponse200,
        VersesByVerseKeyResponse400,
        VersesByVerseKeyResponse401,
        VersesByVerseKeyResponse403,
        VersesByVerseKeyResponse404,
        VersesByVerseKeyResponse422,
        VersesByVerseKeyResponse429,
        VersesByVerseKeyResponse500,
        VersesByVerseKeyResponse502,
        VersesByVerseKeyResponse503,
        VersesByVerseKeyResponse504,
    ]
]:
    """By Specific Verse By Key

     Get a specific ayah with key. Key is combination of surah number and ayah number. 1:1 is first ayah
    of first surah for example.

    10:5 is 5th ayah of 10th surah.

    Args:
        verse_key (str):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByVerseKeyWords]):  Default: VersesByVerseKeyWords.TRUE.
        translations (Union[Unset, str]):
        audio (Union[Unset, int]):
        tafsirs (Union[Unset, str]):
        word_fields (Union[Unset, str]):
        translation_fields (Union[Unset, str]):
        fields (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[VersesByVerseKeyResponse200, VersesByVerseKeyResponse400, VersesByVerseKeyResponse401, VersesByVerseKeyResponse403, VersesByVerseKeyResponse404, VersesByVerseKeyResponse422, VersesByVerseKeyResponse429, VersesByVerseKeyResponse500, VersesByVerseKeyResponse502, VersesByVerseKeyResponse503, VersesByVerseKeyResponse504]]
    """

    kwargs = _get_kwargs(
        verse_key=verse_key,
        language=language,
        words=words,
        translations=translations,
        audio=audio,
        tafsirs=tafsirs,
        word_fields=word_fields,
        translation_fields=translation_fields,
        fields=fields,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    verse_key: str,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByVerseKeyWords] = VersesByVerseKeyWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        VersesByVerseKeyResponse200,
        VersesByVerseKeyResponse400,
        VersesByVerseKeyResponse401,
        VersesByVerseKeyResponse403,
        VersesByVerseKeyResponse404,
        VersesByVerseKeyResponse422,
        VersesByVerseKeyResponse429,
        VersesByVerseKeyResponse500,
        VersesByVerseKeyResponse502,
        VersesByVerseKeyResponse503,
        VersesByVerseKeyResponse504,
    ]
]:
    """By Specific Verse By Key

     Get a specific ayah with key. Key is combination of surah number and ayah number. 1:1 is first ayah
    of first surah for example.

    10:5 is 5th ayah of 10th surah.

    Args:
        verse_key (str):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByVerseKeyWords]):  Default: VersesByVerseKeyWords.TRUE.
        translations (Union[Unset, str]):
        audio (Union[Unset, int]):
        tafsirs (Union[Unset, str]):
        word_fields (Union[Unset, str]):
        translation_fields (Union[Unset, str]):
        fields (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[VersesByVerseKeyResponse200, VersesByVerseKeyResponse400, VersesByVerseKeyResponse401, VersesByVerseKeyResponse403, VersesByVerseKeyResponse404, VersesByVerseKeyResponse422, VersesByVerseKeyResponse429, VersesByVerseKeyResponse500, VersesByVerseKeyResponse502, VersesByVerseKeyResponse503, VersesByVerseKeyResponse504]
    """

    return sync_detailed(
        verse_key=verse_key,
        client=client,
        language=language,
        words=words,
        translations=translations,
        audio=audio,
        tafsirs=tafsirs,
        word_fields=word_fields,
        translation_fields=translation_fields,
        fields=fields,
    ).parsed


async def asyncio_detailed(
    verse_key: str,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByVerseKeyWords] = VersesByVerseKeyWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        VersesByVerseKeyResponse200,
        VersesByVerseKeyResponse400,
        VersesByVerseKeyResponse401,
        VersesByVerseKeyResponse403,
        VersesByVerseKeyResponse404,
        VersesByVerseKeyResponse422,
        VersesByVerseKeyResponse429,
        VersesByVerseKeyResponse500,
        VersesByVerseKeyResponse502,
        VersesByVerseKeyResponse503,
        VersesByVerseKeyResponse504,
    ]
]:
    """By Specific Verse By Key

     Get a specific ayah with key. Key is combination of surah number and ayah number. 1:1 is first ayah
    of first surah for example.

    10:5 is 5th ayah of 10th surah.

    Args:
        verse_key (str):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByVerseKeyWords]):  Default: VersesByVerseKeyWords.TRUE.
        translations (Union[Unset, str]):
        audio (Union[Unset, int]):
        tafsirs (Union[Unset, str]):
        word_fields (Union[Unset, str]):
        translation_fields (Union[Unset, str]):
        fields (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[VersesByVerseKeyResponse200, VersesByVerseKeyResponse400, VersesByVerseKeyResponse401, VersesByVerseKeyResponse403, VersesByVerseKeyResponse404, VersesByVerseKeyResponse422, VersesByVerseKeyResponse429, VersesByVerseKeyResponse500, VersesByVerseKeyResponse502, VersesByVerseKeyResponse503, VersesByVerseKeyResponse504]]
    """

    kwargs = _get_kwargs(
        verse_key=verse_key,
        language=language,
        words=words,
        translations=translations,
        audio=audio,
        tafsirs=tafsirs,
        word_fields=word_fields,
        translation_fields=translation_fields,
        fields=fields,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    verse_key: str,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByVerseKeyWords] = VersesByVerseKeyWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        VersesByVerseKeyResponse200,
        VersesByVerseKeyResponse400,
        VersesByVerseKeyResponse401,
        VersesByVerseKeyResponse403,
        VersesByVerseKeyResponse404,
        VersesByVerseKeyResponse422,
        VersesByVerseKeyResponse429,
        VersesByVerseKeyResponse500,
        VersesByVerseKeyResponse502,
        VersesByVerseKeyResponse503,
        VersesByVerseKeyResponse504,
    ]
]:
    """By Specific Verse By Key

     Get a specific ayah with key. Key is combination of surah number and ayah number. 1:1 is first ayah
    of first surah for example.

    10:5 is 5th ayah of 10th surah.

    Args:
        verse_key (str):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByVerseKeyWords]):  Default: VersesByVerseKeyWords.TRUE.
        translations (Union[Unset, str]):
        audio (Union[Unset, int]):
        tafsirs (Union[Unset, str]):
        word_fields (Union[Unset, str]):
        translation_fields (Union[Unset, str]):
        fields (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[VersesByVerseKeyResponse200, VersesByVerseKeyResponse400, VersesByVerseKeyResponse401, VersesByVerseKeyResponse403, VersesByVerseKeyResponse404, VersesByVerseKeyResponse422, VersesByVerseKeyResponse429, VersesByVerseKeyResponse500, VersesByVerseKeyResponse502, VersesByVerseKeyResponse503, VersesByVerseKeyResponse504]
    """

    return (
        await asyncio_detailed(
            verse_key=verse_key,
            client=client,
            language=language,
            words=words,
            translations=translations,
            audio=audio,
            tafsirs=tafsirs,
            word_fields=word_fields,
            translation_fields=translation_fields,
            fields=fields,
        )
    ).parsed
