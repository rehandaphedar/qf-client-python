from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.quran_verses_code_v2_response_200 import QuranVersesCodeV2Response200
from ...models.quran_verses_code_v2_response_400 import QuranVersesCodeV2Response400
from ...models.quran_verses_code_v2_response_401 import QuranVersesCodeV2Response401
from ...models.quran_verses_code_v2_response_403 import QuranVersesCodeV2Response403
from ...models.quran_verses_code_v2_response_404 import QuranVersesCodeV2Response404
from ...models.quran_verses_code_v2_response_422 import QuranVersesCodeV2Response422
from ...models.quran_verses_code_v2_response_429 import QuranVersesCodeV2Response429
from ...models.quran_verses_code_v2_response_500 import QuranVersesCodeV2Response500
from ...models.quran_verses_code_v2_response_502 import QuranVersesCodeV2Response502
from ...models.quran_verses_code_v2_response_503 import QuranVersesCodeV2Response503
from ...models.quran_verses_code_v2_response_504 import QuranVersesCodeV2Response504
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> dict[str, Any]:
    params: dict[str, Any] = {}

    params["chapter_number"] = chapter_number

    params["juz_number"] = juz_number

    params["page_number"] = page_number

    params["hizb_number"] = hizb_number

    params["rub_el_hizb_number"] = rub_el_hizb_number

    params["verse_key"] = verse_key

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/quran/verses/code_v2",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        QuranVersesCodeV2Response200,
        QuranVersesCodeV2Response400,
        QuranVersesCodeV2Response401,
        QuranVersesCodeV2Response403,
        QuranVersesCodeV2Response404,
        QuranVersesCodeV2Response422,
        QuranVersesCodeV2Response429,
        QuranVersesCodeV2Response500,
        QuranVersesCodeV2Response502,
        QuranVersesCodeV2Response503,
        QuranVersesCodeV2Response504,
    ]
]:
    if response.status_code == 200:
        response_200 = QuranVersesCodeV2Response200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = QuranVersesCodeV2Response400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = QuranVersesCodeV2Response401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = QuranVersesCodeV2Response403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = QuranVersesCodeV2Response404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = QuranVersesCodeV2Response422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = QuranVersesCodeV2Response429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = QuranVersesCodeV2Response500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = QuranVersesCodeV2Response502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = QuranVersesCodeV2Response503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = QuranVersesCodeV2Response504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        QuranVersesCodeV2Response200,
        QuranVersesCodeV2Response400,
        QuranVersesCodeV2Response401,
        QuranVersesCodeV2Response403,
        QuranVersesCodeV2Response404,
        QuranVersesCodeV2Response422,
        QuranVersesCodeV2Response429,
        QuranVersesCodeV2Response500,
        QuranVersesCodeV2Response502,
        QuranVersesCodeV2Response503,
        QuranVersesCodeV2Response504,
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
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        QuranVersesCodeV2Response200,
        QuranVersesCodeV2Response400,
        QuranVersesCodeV2Response401,
        QuranVersesCodeV2Response403,
        QuranVersesCodeV2Response404,
        QuranVersesCodeV2Response422,
        QuranVersesCodeV2Response429,
        QuranVersesCodeV2Response500,
        QuranVersesCodeV2Response502,
        QuranVersesCodeV2Response503,
        QuranVersesCodeV2Response504,
    ]
]:
    """Get V2 Glyph codes of ayah

     Get glyph codes of ayah for QCF v2 font

    Args:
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
        Response[Union[QuranVersesCodeV2Response200, QuranVersesCodeV2Response400, QuranVersesCodeV2Response401, QuranVersesCodeV2Response403, QuranVersesCodeV2Response404, QuranVersesCodeV2Response422, QuranVersesCodeV2Response429, QuranVersesCodeV2Response500, QuranVersesCodeV2Response502, QuranVersesCodeV2Response503, QuranVersesCodeV2Response504]]
    """

    kwargs = _get_kwargs(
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
    *,
    client: Union[AuthenticatedClient, Client],
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        QuranVersesCodeV2Response200,
        QuranVersesCodeV2Response400,
        QuranVersesCodeV2Response401,
        QuranVersesCodeV2Response403,
        QuranVersesCodeV2Response404,
        QuranVersesCodeV2Response422,
        QuranVersesCodeV2Response429,
        QuranVersesCodeV2Response500,
        QuranVersesCodeV2Response502,
        QuranVersesCodeV2Response503,
        QuranVersesCodeV2Response504,
    ]
]:
    """Get V2 Glyph codes of ayah

     Get glyph codes of ayah for QCF v2 font

    Args:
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
        Union[QuranVersesCodeV2Response200, QuranVersesCodeV2Response400, QuranVersesCodeV2Response401, QuranVersesCodeV2Response403, QuranVersesCodeV2Response404, QuranVersesCodeV2Response422, QuranVersesCodeV2Response429, QuranVersesCodeV2Response500, QuranVersesCodeV2Response502, QuranVersesCodeV2Response503, QuranVersesCodeV2Response504]
    """

    return sync_detailed(
        client=client,
        chapter_number=chapter_number,
        juz_number=juz_number,
        page_number=page_number,
        hizb_number=hizb_number,
        rub_el_hizb_number=rub_el_hizb_number,
        verse_key=verse_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Response[
    Union[
        QuranVersesCodeV2Response200,
        QuranVersesCodeV2Response400,
        QuranVersesCodeV2Response401,
        QuranVersesCodeV2Response403,
        QuranVersesCodeV2Response404,
        QuranVersesCodeV2Response422,
        QuranVersesCodeV2Response429,
        QuranVersesCodeV2Response500,
        QuranVersesCodeV2Response502,
        QuranVersesCodeV2Response503,
        QuranVersesCodeV2Response504,
    ]
]:
    """Get V2 Glyph codes of ayah

     Get glyph codes of ayah for QCF v2 font

    Args:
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
        Response[Union[QuranVersesCodeV2Response200, QuranVersesCodeV2Response400, QuranVersesCodeV2Response401, QuranVersesCodeV2Response403, QuranVersesCodeV2Response404, QuranVersesCodeV2Response422, QuranVersesCodeV2Response429, QuranVersesCodeV2Response500, QuranVersesCodeV2Response502, QuranVersesCodeV2Response503, QuranVersesCodeV2Response504]]
    """

    kwargs = _get_kwargs(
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
    *,
    client: Union[AuthenticatedClient, Client],
    chapter_number: Union[Unset, int] = UNSET,
    juz_number: Union[Unset, int] = UNSET,
    page_number: Union[Unset, int] = UNSET,
    hizb_number: Union[Unset, int] = UNSET,
    rub_el_hizb_number: Union[Unset, int] = UNSET,
    verse_key: Union[Unset, str] = UNSET,
) -> Optional[
    Union[
        QuranVersesCodeV2Response200,
        QuranVersesCodeV2Response400,
        QuranVersesCodeV2Response401,
        QuranVersesCodeV2Response403,
        QuranVersesCodeV2Response404,
        QuranVersesCodeV2Response422,
        QuranVersesCodeV2Response429,
        QuranVersesCodeV2Response500,
        QuranVersesCodeV2Response502,
        QuranVersesCodeV2Response503,
        QuranVersesCodeV2Response504,
    ]
]:
    """Get V2 Glyph codes of ayah

     Get glyph codes of ayah for QCF v2 font

    Args:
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
        Union[QuranVersesCodeV2Response200, QuranVersesCodeV2Response400, QuranVersesCodeV2Response401, QuranVersesCodeV2Response403, QuranVersesCodeV2Response404, QuranVersesCodeV2Response422, QuranVersesCodeV2Response429, QuranVersesCodeV2Response500, QuranVersesCodeV2Response502, QuranVersesCodeV2Response503, QuranVersesCodeV2Response504]
    """

    return (
        await asyncio_detailed(
            client=client,
            chapter_number=chapter_number,
            juz_number=juz_number,
            page_number=page_number,
            hizb_number=hizb_number,
            rub_el_hizb_number=rub_el_hizb_number,
            verse_key=verse_key,
        )
    ).parsed
