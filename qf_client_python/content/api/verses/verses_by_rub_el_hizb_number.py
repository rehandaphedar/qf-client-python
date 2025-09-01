from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.verses_by_rub_el_hizb_number_response_200 import (
    VersesByRubElHizbNumberResponse200,
)
from ...models.verses_by_rub_el_hizb_number_response_400 import (
    VersesByRubElHizbNumberResponse400,
)
from ...models.verses_by_rub_el_hizb_number_response_401 import (
    VersesByRubElHizbNumberResponse401,
)
from ...models.verses_by_rub_el_hizb_number_response_403 import (
    VersesByRubElHizbNumberResponse403,
)
from ...models.verses_by_rub_el_hizb_number_response_404 import (
    VersesByRubElHizbNumberResponse404,
)
from ...models.verses_by_rub_el_hizb_number_response_422 import (
    VersesByRubElHizbNumberResponse422,
)
from ...models.verses_by_rub_el_hizb_number_response_429 import (
    VersesByRubElHizbNumberResponse429,
)
from ...models.verses_by_rub_el_hizb_number_response_500 import (
    VersesByRubElHizbNumberResponse500,
)
from ...models.verses_by_rub_el_hizb_number_response_502 import (
    VersesByRubElHizbNumberResponse502,
)
from ...models.verses_by_rub_el_hizb_number_response_503 import (
    VersesByRubElHizbNumberResponse503,
)
from ...models.verses_by_rub_el_hizb_number_response_504 import (
    VersesByRubElHizbNumberResponse504,
)
from ...models.verses_by_rub_el_hizb_number_words import VersesByRubElHizbNumberWords
from ...types import UNSET, Response, Unset


def _get_kwargs(
    rub_el_hizb_number: int,
    *,
    language: Union[Unset, str] = "en",
    words: Union[
        Unset, VersesByRubElHizbNumberWords
    ] = VersesByRubElHizbNumberWords.TRUE,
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
        "url": "/verses/by_rub/{rub_el_hizb_number}".format(
            rub_el_hizb_number=rub_el_hizb_number,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        VersesByRubElHizbNumberResponse200,
        VersesByRubElHizbNumberResponse400,
        VersesByRubElHizbNumberResponse401,
        VersesByRubElHizbNumberResponse403,
        VersesByRubElHizbNumberResponse404,
        VersesByRubElHizbNumberResponse422,
        VersesByRubElHizbNumberResponse429,
        VersesByRubElHizbNumberResponse500,
        VersesByRubElHizbNumberResponse502,
        VersesByRubElHizbNumberResponse503,
        VersesByRubElHizbNumberResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = VersesByRubElHizbNumberResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = VersesByRubElHizbNumberResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = VersesByRubElHizbNumberResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = VersesByRubElHizbNumberResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = VersesByRubElHizbNumberResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = VersesByRubElHizbNumberResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = VersesByRubElHizbNumberResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = VersesByRubElHizbNumberResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = VersesByRubElHizbNumberResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = VersesByRubElHizbNumberResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = VersesByRubElHizbNumberResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        VersesByRubElHizbNumberResponse200,
        VersesByRubElHizbNumberResponse400,
        VersesByRubElHizbNumberResponse401,
        VersesByRubElHizbNumberResponse403,
        VersesByRubElHizbNumberResponse404,
        VersesByRubElHizbNumberResponse422,
        VersesByRubElHizbNumberResponse429,
        VersesByRubElHizbNumberResponse500,
        VersesByRubElHizbNumberResponse502,
        VersesByRubElHizbNumberResponse503,
        VersesByRubElHizbNumberResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    rub_el_hizb_number: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[
        Unset, VersesByRubElHizbNumberWords
    ] = VersesByRubElHizbNumberWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        VersesByRubElHizbNumberResponse200,
        VersesByRubElHizbNumberResponse400,
        VersesByRubElHizbNumberResponse401,
        VersesByRubElHizbNumberResponse403,
        VersesByRubElHizbNumberResponse404,
        VersesByRubElHizbNumberResponse422,
        VersesByRubElHizbNumberResponse429,
        VersesByRubElHizbNumberResponse500,
        VersesByRubElHizbNumberResponse502,
        VersesByRubElHizbNumberResponse503,
        VersesByRubElHizbNumberResponse504,
    ]
]:
    """By Rub el Hizb number

     Get all verses of a specific Rub el Hizb number(1-240).

    Args:
        rub_el_hizb_number (int):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByRubElHizbNumberWords]):  Default:
            VersesByRubElHizbNumberWords.TRUE.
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
        Response[Union[VersesByRubElHizbNumberResponse200, VersesByRubElHizbNumberResponse400, VersesByRubElHizbNumberResponse401, VersesByRubElHizbNumberResponse403, VersesByRubElHizbNumberResponse404, VersesByRubElHizbNumberResponse422, VersesByRubElHizbNumberResponse429, VersesByRubElHizbNumberResponse500, VersesByRubElHizbNumberResponse502, VersesByRubElHizbNumberResponse503, VersesByRubElHizbNumberResponse504]]
    """

    kwargs = _get_kwargs(
        rub_el_hizb_number=rub_el_hizb_number,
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
    rub_el_hizb_number: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[
        Unset, VersesByRubElHizbNumberWords
    ] = VersesByRubElHizbNumberWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        VersesByRubElHizbNumberResponse200,
        VersesByRubElHizbNumberResponse400,
        VersesByRubElHizbNumberResponse401,
        VersesByRubElHizbNumberResponse403,
        VersesByRubElHizbNumberResponse404,
        VersesByRubElHizbNumberResponse422,
        VersesByRubElHizbNumberResponse429,
        VersesByRubElHizbNumberResponse500,
        VersesByRubElHizbNumberResponse502,
        VersesByRubElHizbNumberResponse503,
        VersesByRubElHizbNumberResponse504,
    ]
]:
    """By Rub el Hizb number

     Get all verses of a specific Rub el Hizb number(1-240).

    Args:
        rub_el_hizb_number (int):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByRubElHizbNumberWords]):  Default:
            VersesByRubElHizbNumberWords.TRUE.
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
        Union[VersesByRubElHizbNumberResponse200, VersesByRubElHizbNumberResponse400, VersesByRubElHizbNumberResponse401, VersesByRubElHizbNumberResponse403, VersesByRubElHizbNumberResponse404, VersesByRubElHizbNumberResponse422, VersesByRubElHizbNumberResponse429, VersesByRubElHizbNumberResponse500, VersesByRubElHizbNumberResponse502, VersesByRubElHizbNumberResponse503, VersesByRubElHizbNumberResponse504]
    """

    return sync_detailed(
        rub_el_hizb_number=rub_el_hizb_number,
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
    rub_el_hizb_number: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[
        Unset, VersesByRubElHizbNumberWords
    ] = VersesByRubElHizbNumberWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        VersesByRubElHizbNumberResponse200,
        VersesByRubElHizbNumberResponse400,
        VersesByRubElHizbNumberResponse401,
        VersesByRubElHizbNumberResponse403,
        VersesByRubElHizbNumberResponse404,
        VersesByRubElHizbNumberResponse422,
        VersesByRubElHizbNumberResponse429,
        VersesByRubElHizbNumberResponse500,
        VersesByRubElHizbNumberResponse502,
        VersesByRubElHizbNumberResponse503,
        VersesByRubElHizbNumberResponse504,
    ]
]:
    """By Rub el Hizb number

     Get all verses of a specific Rub el Hizb number(1-240).

    Args:
        rub_el_hizb_number (int):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByRubElHizbNumberWords]):  Default:
            VersesByRubElHizbNumberWords.TRUE.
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
        Response[Union[VersesByRubElHizbNumberResponse200, VersesByRubElHizbNumberResponse400, VersesByRubElHizbNumberResponse401, VersesByRubElHizbNumberResponse403, VersesByRubElHizbNumberResponse404, VersesByRubElHizbNumberResponse422, VersesByRubElHizbNumberResponse429, VersesByRubElHizbNumberResponse500, VersesByRubElHizbNumberResponse502, VersesByRubElHizbNumberResponse503, VersesByRubElHizbNumberResponse504]]
    """

    kwargs = _get_kwargs(
        rub_el_hizb_number=rub_el_hizb_number,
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
    rub_el_hizb_number: int,
    *,
    client: Union[AuthenticatedClient, Client],
    language: Union[Unset, str] = "en",
    words: Union[
        Unset, VersesByRubElHizbNumberWords
    ] = VersesByRubElHizbNumberWords.TRUE,
    translations: Union[Unset, str] = UNSET,
    audio: Union[Unset, int] = UNSET,
    tafsirs: Union[Unset, str] = UNSET,
    word_fields: Union[Unset, str] = UNSET,
    translation_fields: Union[Unset, str] = UNSET,
    fields: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        VersesByRubElHizbNumberResponse200,
        VersesByRubElHizbNumberResponse400,
        VersesByRubElHizbNumberResponse401,
        VersesByRubElHizbNumberResponse403,
        VersesByRubElHizbNumberResponse404,
        VersesByRubElHizbNumberResponse422,
        VersesByRubElHizbNumberResponse429,
        VersesByRubElHizbNumberResponse500,
        VersesByRubElHizbNumberResponse502,
        VersesByRubElHizbNumberResponse503,
        VersesByRubElHizbNumberResponse504,
    ]
]:
    """By Rub el Hizb number

     Get all verses of a specific Rub el Hizb number(1-240).

    Args:
        rub_el_hizb_number (int):
        language (Union[Unset, str]):  Default: 'en'.
        words (Union[Unset, VersesByRubElHizbNumberWords]):  Default:
            VersesByRubElHizbNumberWords.TRUE.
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
        Union[VersesByRubElHizbNumberResponse200, VersesByRubElHizbNumberResponse400, VersesByRubElHizbNumberResponse401, VersesByRubElHizbNumberResponse403, VersesByRubElHizbNumberResponse404, VersesByRubElHizbNumberResponse422, VersesByRubElHizbNumberResponse429, VersesByRubElHizbNumberResponse500, VersesByRubElHizbNumberResponse502, VersesByRubElHizbNumberResponse503, VersesByRubElHizbNumberResponse504]
    """

    return (
        await asyncio_detailed(
            rub_el_hizb_number=rub_el_hizb_number,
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
