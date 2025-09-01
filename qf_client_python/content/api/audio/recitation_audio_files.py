from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recitation_audio_files_response_200 import (
    RecitationAudioFilesResponse200,
)
from ...models.recitation_audio_files_response_400 import (
    RecitationAudioFilesResponse400,
)
from ...models.recitation_audio_files_response_401 import (
    RecitationAudioFilesResponse401,
)
from ...models.recitation_audio_files_response_403 import (
    RecitationAudioFilesResponse403,
)
from ...models.recitation_audio_files_response_404 import (
    RecitationAudioFilesResponse404,
)
from ...models.recitation_audio_files_response_422 import (
    RecitationAudioFilesResponse422,
)
from ...models.recitation_audio_files_response_429 import (
    RecitationAudioFilesResponse429,
)
from ...models.recitation_audio_files_response_500 import (
    RecitationAudioFilesResponse500,
)
from ...models.recitation_audio_files_response_502 import (
    RecitationAudioFilesResponse502,
)
from ...models.recitation_audio_files_response_503 import (
    RecitationAudioFilesResponse503,
)
from ...models.recitation_audio_files_response_504 import (
    RecitationAudioFilesResponse504,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    recitation_id: float,
    *,
    fields: Union[Unset, str] = UNSET,
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["fields"] = fields

    params["chapter_number"] = chapter_number

    params["juz_number"] = juz_number

    params["page_number"] = page_number

    params["hizb_number"] = hizb_number

    params["rub_el_hizb_number"] = rub_el_hizb_number

    params["verse_key"] = verse_key

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/quran/recitations/{recitation_id}".format(
            recitation_id=recitation_id,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        RecitationAudioFilesResponse200,
        RecitationAudioFilesResponse400,
        RecitationAudioFilesResponse401,
        RecitationAudioFilesResponse403,
        RecitationAudioFilesResponse404,
        RecitationAudioFilesResponse422,
        RecitationAudioFilesResponse429,
        RecitationAudioFilesResponse500,
        RecitationAudioFilesResponse502,
        RecitationAudioFilesResponse503,
        RecitationAudioFilesResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = RecitationAudioFilesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = RecitationAudioFilesResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = RecitationAudioFilesResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = RecitationAudioFilesResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = RecitationAudioFilesResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = RecitationAudioFilesResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = RecitationAudioFilesResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = RecitationAudioFilesResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = RecitationAudioFilesResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = RecitationAudioFilesResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = RecitationAudioFilesResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        RecitationAudioFilesResponse200,
        RecitationAudioFilesResponse400,
        RecitationAudioFilesResponse401,
        RecitationAudioFilesResponse403,
        RecitationAudioFilesResponse404,
        RecitationAudioFilesResponse422,
        RecitationAudioFilesResponse429,
        RecitationAudioFilesResponse500,
        RecitationAudioFilesResponse502,
        RecitationAudioFilesResponse503,
        RecitationAudioFilesResponse504,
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
    *,
    client: Union[AuthenticatedClient, Client],
    fields: Union[Unset, str] = UNSET,
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        RecitationAudioFilesResponse200,
        RecitationAudioFilesResponse400,
        RecitationAudioFilesResponse401,
        RecitationAudioFilesResponse403,
        RecitationAudioFilesResponse404,
        RecitationAudioFilesResponse422,
        RecitationAudioFilesResponse429,
        RecitationAudioFilesResponse500,
        RecitationAudioFilesResponse502,
        RecitationAudioFilesResponse503,
        RecitationAudioFilesResponse504,
    ]
]:
    """Get list of Audio files of single recitation

     Get list of AudioFile for a single recitation. See
    [/resources/recitations](/docs/content_apis_versioned/recitations) endpoint to fetch available
    recitations.

    You can also include more fields of audio files using `fields` query string.

    Args:
        recitation_id (float):
        fields (Union[Unset, str]):
        chapter_number (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        page_number (Union[Unset, int]):
        hizb_number (Union[Unset, int]):
        rub_el_hizb_number (Union[Unset, int]):
        verse_key (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RecitationAudioFilesResponse200, RecitationAudioFilesResponse400, RecitationAudioFilesResponse401, RecitationAudioFilesResponse403, RecitationAudioFilesResponse404, RecitationAudioFilesResponse422, RecitationAudioFilesResponse429, RecitationAudioFilesResponse500, RecitationAudioFilesResponse502, RecitationAudioFilesResponse503, RecitationAudioFilesResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        fields=fields,
        chapter_number=chapter_number,
        juz_number=juz_number,
        page_number=page_number,
        hizb_number=hizb_number,
        rub_el_hizb_number=rub_el_hizb_number,
        verse_key=verse_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    recitation_id: float,
    *,
    client: Union[AuthenticatedClient, Client],
    fields: Union[Unset, str] = UNSET,
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        RecitationAudioFilesResponse200,
        RecitationAudioFilesResponse400,
        RecitationAudioFilesResponse401,
        RecitationAudioFilesResponse403,
        RecitationAudioFilesResponse404,
        RecitationAudioFilesResponse422,
        RecitationAudioFilesResponse429,
        RecitationAudioFilesResponse500,
        RecitationAudioFilesResponse502,
        RecitationAudioFilesResponse503,
        RecitationAudioFilesResponse504,
    ]
]:
    """Get list of Audio files of single recitation

     Get list of AudioFile for a single recitation. See
    [/resources/recitations](/docs/content_apis_versioned/recitations) endpoint to fetch available
    recitations.

    You can also include more fields of audio files using `fields` query string.

    Args:
        recitation_id (float):
        fields (Union[Unset, str]):
        chapter_number (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        page_number (Union[Unset, int]):
        hizb_number (Union[Unset, int]):
        rub_el_hizb_number (Union[Unset, int]):
        verse_key (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RecitationAudioFilesResponse200, RecitationAudioFilesResponse400, RecitationAudioFilesResponse401, RecitationAudioFilesResponse403, RecitationAudioFilesResponse404, RecitationAudioFilesResponse422, RecitationAudioFilesResponse429, RecitationAudioFilesResponse500, RecitationAudioFilesResponse502, RecitationAudioFilesResponse503, RecitationAudioFilesResponse504]
    """

    return sync_detailed(
        recitation_id=recitation_id,
        client=client,
        fields=fields,
        chapter_number=chapter_number,
        juz_number=juz_number,
        page_number=page_number,
        hizb_number=hizb_number,
        rub_el_hizb_number=rub_el_hizb_number,
        verse_key=verse_key,
    ).parsed


async def asyncio_detailed(
    recitation_id: float,
    *,
    client: Union[AuthenticatedClient, Client],
    fields: Union[Unset, str] = UNSET,
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        RecitationAudioFilesResponse200,
        RecitationAudioFilesResponse400,
        RecitationAudioFilesResponse401,
        RecitationAudioFilesResponse403,
        RecitationAudioFilesResponse404,
        RecitationAudioFilesResponse422,
        RecitationAudioFilesResponse429,
        RecitationAudioFilesResponse500,
        RecitationAudioFilesResponse502,
        RecitationAudioFilesResponse503,
        RecitationAudioFilesResponse504,
    ]
]:
    """Get list of Audio files of single recitation

     Get list of AudioFile for a single recitation. See
    [/resources/recitations](/docs/content_apis_versioned/recitations) endpoint to fetch available
    recitations.

    You can also include more fields of audio files using `fields` query string.

    Args:
        recitation_id (float):
        fields (Union[Unset, str]):
        chapter_number (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        page_number (Union[Unset, int]):
        hizb_number (Union[Unset, int]):
        rub_el_hizb_number (Union[Unset, int]):
        verse_key (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[RecitationAudioFilesResponse200, RecitationAudioFilesResponse400, RecitationAudioFilesResponse401, RecitationAudioFilesResponse403, RecitationAudioFilesResponse404, RecitationAudioFilesResponse422, RecitationAudioFilesResponse429, RecitationAudioFilesResponse500, RecitationAudioFilesResponse502, RecitationAudioFilesResponse503, RecitationAudioFilesResponse504]]
    """

    kwargs = _get_kwargs(
        recitation_id=recitation_id,
        fields=fields,
        chapter_number=chapter_number,
        juz_number=juz_number,
        page_number=page_number,
        hizb_number=hizb_number,
        rub_el_hizb_number=rub_el_hizb_number,
        verse_key=verse_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    recitation_id: float,
    *,
    client: Union[AuthenticatedClient, Client],
    fields: Union[Unset, str] = UNSET,
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        RecitationAudioFilesResponse200,
        RecitationAudioFilesResponse400,
        RecitationAudioFilesResponse401,
        RecitationAudioFilesResponse403,
        RecitationAudioFilesResponse404,
        RecitationAudioFilesResponse422,
        RecitationAudioFilesResponse429,
        RecitationAudioFilesResponse500,
        RecitationAudioFilesResponse502,
        RecitationAudioFilesResponse503,
        RecitationAudioFilesResponse504,
    ]
]:
    """Get list of Audio files of single recitation

     Get list of AudioFile for a single recitation. See
    [/resources/recitations](/docs/content_apis_versioned/recitations) endpoint to fetch available
    recitations.

    You can also include more fields of audio files using `fields` query string.

    Args:
        recitation_id (float):
        fields (Union[Unset, str]):
        chapter_number (Union[Unset, int]):
        juz_number (Union[Unset, int]):
        page_number (Union[Unset, int]):
        hizb_number (Union[Unset, int]):
        rub_el_hizb_number (Union[Unset, int]):
        verse_key (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[RecitationAudioFilesResponse200, RecitationAudioFilesResponse400, RecitationAudioFilesResponse401, RecitationAudioFilesResponse403, RecitationAudioFilesResponse404, RecitationAudioFilesResponse422, RecitationAudioFilesResponse429, RecitationAudioFilesResponse500, RecitationAudioFilesResponse502, RecitationAudioFilesResponse503, RecitationAudioFilesResponse504]
    """

    return (
        await asyncio_detailed(
            recitation_id=recitation_id,
            client=client,
            fields=fields,
            chapter_number=chapter_number,
            juz_number=juz_number,
            page_number=page_number,
            hizb_number=hizb_number,
            rub_el_hizb_number=rub_el_hizb_number,
            verse_key=verse_key,
        )
    ).parsed
