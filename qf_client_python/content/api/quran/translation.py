from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.translation_response_200 import TranslationResponse200
from ...models.translation_response_400 import TranslationResponse400
from ...models.translation_response_401 import TranslationResponse401
from ...models.translation_response_403 import TranslationResponse403
from ...models.translation_response_404 import TranslationResponse404
from ...models.translation_response_422 import TranslationResponse422
from ...models.translation_response_429 import TranslationResponse429
from ...models.translation_response_500 import TranslationResponse500
from ...models.translation_response_502 import TranslationResponse502
from ...models.translation_response_503 import TranslationResponse503
from ...models.translation_response_504 import TranslationResponse504
from ...types import UNSET, Response, Unset


def _get_kwargs(
    translation_id: float,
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
        "url": "/quran/translations/{translation_id}".format(
            translation_id=translation_id,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        TranslationResponse200,
        TranslationResponse400,
        TranslationResponse401,
        TranslationResponse403,
        TranslationResponse404,
        TranslationResponse422,
        TranslationResponse429,
        TranslationResponse500,
        TranslationResponse502,
        TranslationResponse503,
        TranslationResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = TranslationResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = TranslationResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = TranslationResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = TranslationResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = TranslationResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = TranslationResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = TranslationResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = TranslationResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = TranslationResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = TranslationResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = TranslationResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        TranslationResponse200,
        TranslationResponse400,
        TranslationResponse401,
        TranslationResponse403,
        TranslationResponse404,
        TranslationResponse422,
        TranslationResponse429,
        TranslationResponse500,
        TranslationResponse502,
        TranslationResponse503,
        TranslationResponse504,
    ]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    translation_id: float,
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
        TranslationResponse200,
        TranslationResponse400,
        TranslationResponse401,
        TranslationResponse403,
        TranslationResponse404,
        TranslationResponse422,
        TranslationResponse429,
        TranslationResponse500,
        TranslationResponse502,
        TranslationResponse503,
        TranslationResponse504,
    ]
]:
    """Get a single translation

     Get a single Translation of all ayah.

    See [/resources/translations](/docs/content_apis_versioned/translations) endpoint to fetch available
    translations.

    You can also include more fields of translation using `fields` query string.

    Args:
        translation_id (float):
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
        Response[Union[TranslationResponse200, TranslationResponse400, TranslationResponse401, TranslationResponse403, TranslationResponse404, TranslationResponse422, TranslationResponse429, TranslationResponse500, TranslationResponse502, TranslationResponse503, TranslationResponse504]]
    """

    kwargs = _get_kwargs(
        translation_id=translation_id,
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
    translation_id: float,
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
        TranslationResponse200,
        TranslationResponse400,
        TranslationResponse401,
        TranslationResponse403,
        TranslationResponse404,
        TranslationResponse422,
        TranslationResponse429,
        TranslationResponse500,
        TranslationResponse502,
        TranslationResponse503,
        TranslationResponse504,
    ]
]:
    """Get a single translation

     Get a single Translation of all ayah.

    See [/resources/translations](/docs/content_apis_versioned/translations) endpoint to fetch available
    translations.

    You can also include more fields of translation using `fields` query string.

    Args:
        translation_id (float):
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
        Union[TranslationResponse200, TranslationResponse400, TranslationResponse401, TranslationResponse403, TranslationResponse404, TranslationResponse422, TranslationResponse429, TranslationResponse500, TranslationResponse502, TranslationResponse503, TranslationResponse504]
    """

    return sync_detailed(
        translation_id=translation_id,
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
    translation_id: float,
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
        TranslationResponse200,
        TranslationResponse400,
        TranslationResponse401,
        TranslationResponse403,
        TranslationResponse404,
        TranslationResponse422,
        TranslationResponse429,
        TranslationResponse500,
        TranslationResponse502,
        TranslationResponse503,
        TranslationResponse504,
    ]
]:
    """Get a single translation

     Get a single Translation of all ayah.

    See [/resources/translations](/docs/content_apis_versioned/translations) endpoint to fetch available
    translations.

    You can also include more fields of translation using `fields` query string.

    Args:
        translation_id (float):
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
        Response[Union[TranslationResponse200, TranslationResponse400, TranslationResponse401, TranslationResponse403, TranslationResponse404, TranslationResponse422, TranslationResponse429, TranslationResponse500, TranslationResponse502, TranslationResponse503, TranslationResponse504]]
    """

    kwargs = _get_kwargs(
        translation_id=translation_id,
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
    translation_id: float,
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
        TranslationResponse200,
        TranslationResponse400,
        TranslationResponse401,
        TranslationResponse403,
        TranslationResponse404,
        TranslationResponse422,
        TranslationResponse429,
        TranslationResponse500,
        TranslationResponse502,
        TranslationResponse503,
        TranslationResponse504,
    ]
]:
    """Get a single translation

     Get a single Translation of all ayah.

    See [/resources/translations](/docs/content_apis_versioned/translations) endpoint to fetch available
    translations.

    You can also include more fields of translation using `fields` query string.

    Args:
        translation_id (float):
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
        Union[TranslationResponse200, TranslationResponse400, TranslationResponse401, TranslationResponse403, TranslationResponse404, TranslationResponse422, TranslationResponse429, TranslationResponse500, TranslationResponse502, TranslationResponse503, TranslationResponse504]
    """

    return (
        await asyncio_detailed(
            translation_id=translation_id,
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
