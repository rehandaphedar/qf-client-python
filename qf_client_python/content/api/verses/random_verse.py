from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.random_verse_response_200 import RandomVerseResponse200
from ...models.random_verse_response_400 import RandomVerseResponse400
from ...models.random_verse_response_401 import RandomVerseResponse401
from ...models.random_verse_response_403 import RandomVerseResponse403
from ...models.random_verse_response_404 import RandomVerseResponse404
from ...models.random_verse_response_422 import RandomVerseResponse422
from ...models.random_verse_response_429 import RandomVerseResponse429
from ...models.random_verse_response_500 import RandomVerseResponse500
from ...models.random_verse_response_502 import RandomVerseResponse502
from ...models.random_verse_response_503 import RandomVerseResponse503
from ...models.random_verse_response_504 import RandomVerseResponse504
from ...models.random_verse_words import RandomVerseWords
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    chapter_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    ruku_number: Union[Unset, int] = UNSET,
    manzil_number: Union[Unset, int] = UNSET,
    language: Union[Unset, str] = "en",
    words: Union[Unset, RandomVerseWords] = RandomVerseWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["chapter_number"] = chapter_number

    params["page_number"] = page_number

    params["juz_number"] = juz_number

    params["hizb_number"] = hizb_number

    params["rub_el_hizb_number"] = rub_el_hizb_number

    params["ruku_number"] = ruku_number

    params["manzil_number"] = manzil_number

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
        "url": "/verses/random",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        RandomVerseResponse200,
        RandomVerseResponse400,
        RandomVerseResponse401,
        RandomVerseResponse403,
        RandomVerseResponse404,
        RandomVerseResponse422,
        RandomVerseResponse429,
        RandomVerseResponse500,
        RandomVerseResponse502,
        RandomVerseResponse503,
        RandomVerseResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = RandomVerseResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = RandomVerseResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = RandomVerseResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = RandomVerseResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = RandomVerseResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = RandomVerseResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = RandomVerseResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RandomVerseResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = RandomVerseResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = RandomVerseResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = RandomVerseResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        RandomVerseResponse200,
        RandomVerseResponse400,
        RandomVerseResponse401,
        RandomVerseResponse403,
        RandomVerseResponse404,
        RandomVerseResponse422,
        RandomVerseResponse429,
        RandomVerseResponse500,
        RandomVerseResponse502,
        RandomVerseResponse503,
        RandomVerseResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    chapter_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    ruku_number: Union[Unset, int] = UNSET,
    manzil_number: Union[Unset, int] = UNSET,
    language: Union[Unset, str] = "en",
    words: Union[Unset, RandomVerseWords] = RandomVerseWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        RandomVerseResponse200,
        RandomVerseResponse400,
        RandomVerseResponse401,
        RandomVerseResponse403,
        RandomVerseResponse404,
        RandomVerseResponse422,
        RandomVerseResponse429,
        RandomVerseResponse500,
        RandomVerseResponse502,
        RandomVerseResponse503,
        RandomVerseResponse504,
    ]
]:
    """Get random ayah

     Get a random verse. You can get random verse from a specific `chapter`,`page`, `juz`, `hizb`, `rub-
    el-hizb`, `ruku`, `manzil`, or from whole Quran.

    Args:
        chapter_number (Union[Unset, int]):
        page_number (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        hizb_number (Union[Unset, int]):
        rub_el_hizb_number (Union[Unset, int]):
        ruku_number (Union[Unset, int]):
        manzil_number (Union[Unset, int]):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, RandomVerseWords]):  Default: RandomVerseWords.TRUE.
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
        Response[Union[RandomVerseResponse200, RandomVerseResponse400, RandomVerseResponse401, RandomVerseResponse403, RandomVerseResponse404, RandomVerseResponse422, RandomVerseResponse429, RandomVerseResponse500, RandomVerseResponse502, RandomVerseResponse503, RandomVerseResponse504]]
    """

    kwargs = _get_kwargs(
        chapter_number=chapter_number,
        page_number=page_number,
        juz_number=juz_number,
        hizb_number=hizb_number,
        rub_el_hizb_number=rub_el_hizb_number,
        ruku_number=ruku_number,
        manzil_number=manzil_number,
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
    *,
    client: Union[AuthenticatedClient, Client],
    chapter_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    ruku_number: Union[Unset, int] = UNSET,
    manzil_number: Union[Unset, int] = UNSET,
    language: Union[Unset, str] = "en",
    words: Union[Unset, RandomVerseWords] = RandomVerseWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        RandomVerseResponse200,
        RandomVerseResponse400,
        RandomVerseResponse401,
        RandomVerseResponse403,
        RandomVerseResponse404,
        RandomVerseResponse422,
        RandomVerseResponse429,
        RandomVerseResponse500,
        RandomVerseResponse502,
        RandomVerseResponse503,
        RandomVerseResponse504,
    ]
]:
    """Get random ayah

     Get a random verse. You can get random verse from a specific `chapter`,`page`, `juz`, `hizb`, `rub-
    el-hizb`, `ruku`, `manzil`, or from whole Quran.

    Args:
        chapter_number (Union[Unset, int]):
        page_number (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        hizb_number (Union[Unset, int]):
        rub_el_hizb_number (Union[Unset, int]):
        ruku_number (Union[Unset, int]):
        manzil_number (Union[Unset, int]):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, RandomVerseWords]):  Default: RandomVerseWords.TRUE.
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
        Union[RandomVerseResponse200, RandomVerseResponse400, RandomVerseResponse401, RandomVerseResponse403, RandomVerseResponse404, RandomVerseResponse422, RandomVerseResponse429, RandomVerseResponse500, RandomVerseResponse502, RandomVerseResponse503, RandomVerseResponse504]
    """

    return sync_detailed(
        client=client,
        chapter_number=chapter_number,
        page_number=page_number,
        juz_number=juz_number,
        hizb_number=hizb_number,
        rub_el_hizb_number=rub_el_hizb_number,
        ruku_number=ruku_number,
        manzil_number=manzil_number,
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
    *,
    client: Union[AuthenticatedClient, Client],
    chapter_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    ruku_number: Union[Unset, int] = UNSET,
    manzil_number: Union[Unset, int] = UNSET,
    language: Union[Unset, str] = "en",
    words: Union[Unset, RandomVerseWords] = RandomVerseWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        RandomVerseResponse200,
        RandomVerseResponse400,
        RandomVerseResponse401,
        RandomVerseResponse403,
        RandomVerseResponse404,
        RandomVerseResponse422,
        RandomVerseResponse429,
        RandomVerseResponse500,
        RandomVerseResponse502,
        RandomVerseResponse503,
        RandomVerseResponse504,
    ]
]:
    """Get random ayah

     Get a random verse. You can get random verse from a specific `chapter`,`page`, `juz`, `hizb`, `rub-
    el-hizb`, `ruku`, `manzil`, or from whole Quran.

    Args:
        chapter_number (Union[Unset, int]):
        page_number (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        hizb_number (Union[Unset, int]):
        rub_el_hizb_number (Union[Unset, int]):
        ruku_number (Union[Unset, int]):
        manzil_number (Union[Unset, int]):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, RandomVerseWords]):  Default: RandomVerseWords.TRUE.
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
        Response[Union[RandomVerseResponse200, RandomVerseResponse400, RandomVerseResponse401, RandomVerseResponse403, RandomVerseResponse404, RandomVerseResponse422, RandomVerseResponse429, RandomVerseResponse500, RandomVerseResponse502, RandomVerseResponse503, RandomVerseResponse504]]
    """

    kwargs = _get_kwargs(
        chapter_number=chapter_number,
        page_number=page_number,
        juz_number=juz_number,
        hizb_number=hizb_number,
        rub_el_hizb_number=rub_el_hizb_number,
        ruku_number=ruku_number,
        manzil_number=manzil_number,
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
    *,
    client: Union[AuthenticatedClient, Client],
    chapter_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    ruku_number: Union[Unset, int] = UNSET,
    manzil_number: Union[Unset, int] = UNSET,
    language: Union[Unset, str] = "en",
    words: Union[Unset, RandomVerseWords] = RandomVerseWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        RandomVerseResponse200,
        RandomVerseResponse400,
        RandomVerseResponse401,
        RandomVerseResponse403,
        RandomVerseResponse404,
        RandomVerseResponse422,
        RandomVerseResponse429,
        RandomVerseResponse500,
        RandomVerseResponse502,
        RandomVerseResponse503,
        RandomVerseResponse504,
    ]
]:
    """Get random ayah

     Get a random verse. You can get random verse from a specific `chapter`,`page`, `juz`, `hizb`, `rub-
    el-hizb`, `ruku`, `manzil`, or from whole Quran.

    Args:
        chapter_number (Union[Unset, int]):
        page_number (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        hizb_number (Union[Unset, int]):
        rub_el_hizb_number (Union[Unset, int]):
        ruku_number (Union[Unset, int]):
        manzil_number (Union[Unset, int]):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, RandomVerseWords]):  Default: RandomVerseWords.TRUE.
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
        Union[RandomVerseResponse200, RandomVerseResponse400, RandomVerseResponse401, RandomVerseResponse403, RandomVerseResponse404, RandomVerseResponse422, RandomVerseResponse429, RandomVerseResponse500, RandomVerseResponse502, RandomVerseResponse503, RandomVerseResponse504]
    """

    return (
        await asyncio_detailed(
            client=client,
            chapter_number=chapter_number,
            page_number=page_number,
            juz_number=juz_number,
            hizb_number=hizb_number,
            rub_el_hizb_number=rub_el_hizb_number,
            ruku_number=ruku_number,
            manzil_number=manzil_number,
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
