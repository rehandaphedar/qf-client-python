from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.verses_by_page_number_response_200 import VersesByPageNumberResponse200
from ...models.verses_by_page_number_response_400 import VersesByPageNumberResponse400
from ...models.verses_by_page_number_response_401 import VersesByPageNumberResponse401
from ...models.verses_by_page_number_response_403 import VersesByPageNumberResponse403
from ...models.verses_by_page_number_response_404 import VersesByPageNumberResponse404
from ...models.verses_by_page_number_response_422 import VersesByPageNumberResponse422
from ...models.verses_by_page_number_response_429 import VersesByPageNumberResponse429
from ...models.verses_by_page_number_response_500 import VersesByPageNumberResponse500
from ...models.verses_by_page_number_response_502 import VersesByPageNumberResponse502
from ...models.verses_by_page_number_response_503 import VersesByPageNumberResponse503
from ...models.verses_by_page_number_response_504 import VersesByPageNumberResponse504
from ...models.verses_by_page_number_words import VersesByPageNumberWords
from ...types import UNSET, Response, Unset


def _get_kwargs(
    page_number: int,
    *,
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByPageNumberWords] = VersesByPageNumberWords.TRUE,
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
        "url": "/verses/by_page/{page_number}".format(
            page_number=page_number,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        VersesByPageNumberResponse200,
        VersesByPageNumberResponse400,
        VersesByPageNumberResponse401,
        VersesByPageNumberResponse403,
        VersesByPageNumberResponse404,
        VersesByPageNumberResponse422,
        VersesByPageNumberResponse429,
        VersesByPageNumberResponse500,
        VersesByPageNumberResponse502,
        VersesByPageNumberResponse503,
        VersesByPageNumberResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = VersesByPageNumberResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = VersesByPageNumberResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = VersesByPageNumberResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = VersesByPageNumberResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = VersesByPageNumberResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = VersesByPageNumberResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = VersesByPageNumberResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = VersesByPageNumberResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = VersesByPageNumberResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = VersesByPageNumberResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = VersesByPageNumberResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        VersesByPageNumberResponse200,
        VersesByPageNumberResponse400,
        VersesByPageNumberResponse401,
        VersesByPageNumberResponse403,
        VersesByPageNumberResponse404,
        VersesByPageNumberResponse422,
        VersesByPageNumberResponse429,
        VersesByPageNumberResponse500,
        VersesByPageNumberResponse502,
        VersesByPageNumberResponse503,
        VersesByPageNumberResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    page_number: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByPageNumberWords] = VersesByPageNumberWords.TRUE,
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
        VersesByPageNumberResponse200,
        VersesByPageNumberResponse400,
        VersesByPageNumberResponse401,
        VersesByPageNumberResponse403,
        VersesByPageNumberResponse404,
        VersesByPageNumberResponse422,
        VersesByPageNumberResponse429,
        VersesByPageNumberResponse500,
        VersesByPageNumberResponse502,
        VersesByPageNumberResponse503,
        VersesByPageNumberResponse504,
    ]
]:
    """By Page

     Get all verses of a specific Madani Mushaf page(1 to 604)

    Args:
        page_number (int):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByPageNumberWords]):  Default: VersesByPageNumberWords.TRUE.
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
        Response[Union[VersesByPageNumberResponse200, VersesByPageNumberResponse400, VersesByPageNumberResponse401, VersesByPageNumberResponse403, VersesByPageNumberResponse404, VersesByPageNumberResponse422, VersesByPageNumberResponse429, VersesByPageNumberResponse500, VersesByPageNumberResponse502, VersesByPageNumberResponse503, VersesByPageNumberResponse504]]
    """

    kwargs = _get_kwargs(
        page_number=page_number,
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
    page_number: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByPageNumberWords] = VersesByPageNumberWords.TRUE,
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
        VersesByPageNumberResponse200,
        VersesByPageNumberResponse400,
        VersesByPageNumberResponse401,
        VersesByPageNumberResponse403,
        VersesByPageNumberResponse404,
        VersesByPageNumberResponse422,
        VersesByPageNumberResponse429,
        VersesByPageNumberResponse500,
        VersesByPageNumberResponse502,
        VersesByPageNumberResponse503,
        VersesByPageNumberResponse504,
    ]
]:
    """By Page

     Get all verses of a specific Madani Mushaf page(1 to 604)

    Args:
        page_number (int):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByPageNumberWords]):  Default: VersesByPageNumberWords.TRUE.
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
        Union[VersesByPageNumberResponse200, VersesByPageNumberResponse400, VersesByPageNumberResponse401, VersesByPageNumberResponse403, VersesByPageNumberResponse404, VersesByPageNumberResponse422, VersesByPageNumberResponse429, VersesByPageNumberResponse500, VersesByPageNumberResponse502, VersesByPageNumberResponse503, VersesByPageNumberResponse504]
    """

    return sync_detailed(
        page_number=page_number,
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
    page_number: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByPageNumberWords] = VersesByPageNumberWords.TRUE,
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
        VersesByPageNumberResponse200,
        VersesByPageNumberResponse400,
        VersesByPageNumberResponse401,
        VersesByPageNumberResponse403,
        VersesByPageNumberResponse404,
        VersesByPageNumberResponse422,
        VersesByPageNumberResponse429,
        VersesByPageNumberResponse500,
        VersesByPageNumberResponse502,
        VersesByPageNumberResponse503,
        VersesByPageNumberResponse504,
    ]
]:
    """By Page

     Get all verses of a specific Madani Mushaf page(1 to 604)

    Args:
        page_number (int):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByPageNumberWords]):  Default: VersesByPageNumberWords.TRUE.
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
        Response[Union[VersesByPageNumberResponse200, VersesByPageNumberResponse400, VersesByPageNumberResponse401, VersesByPageNumberResponse403, VersesByPageNumberResponse404, VersesByPageNumberResponse422, VersesByPageNumberResponse429, VersesByPageNumberResponse500, VersesByPageNumberResponse502, VersesByPageNumberResponse503, VersesByPageNumberResponse504]]
    """

    kwargs = _get_kwargs(
        page_number=page_number,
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
    page_number: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[Unset, VersesByPageNumberWords] = VersesByPageNumberWords.TRUE,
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
        VersesByPageNumberResponse200,
        VersesByPageNumberResponse400,
        VersesByPageNumberResponse401,
        VersesByPageNumberResponse403,
        VersesByPageNumberResponse404,
        VersesByPageNumberResponse422,
        VersesByPageNumberResponse429,
        VersesByPageNumberResponse500,
        VersesByPageNumberResponse502,
        VersesByPageNumberResponse503,
        VersesByPageNumberResponse504,
    ]
]:
    """By Page

     Get all verses of a specific Madani Mushaf page(1 to 604)

    Args:
        page_number (int):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByPageNumberWords]):  Default: VersesByPageNumberWords.TRUE.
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
        Union[VersesByPageNumberResponse200, VersesByPageNumberResponse400, VersesByPageNumberResponse401, VersesByPageNumberResponse403, VersesByPageNumberResponse404, VersesByPageNumberResponse422, VersesByPageNumberResponse429, VersesByPageNumberResponse500, VersesByPageNumberResponse502, VersesByPageNumberResponse503, VersesByPageNumberResponse504]
    """

    return (
        await asyncio_detailed(
            page_number=page_number,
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
