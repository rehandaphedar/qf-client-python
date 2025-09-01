from http import HTTPStatus
from typing import Any, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.quran_verses_uthmani_response_200 import QuranVersesUthmaniResponse200
from ...models.quran_verses_uthmani_response_400 import QuranVersesUthmaniResponse400
from ...models.quran_verses_uthmani_response_401 import QuranVersesUthmaniResponse401
from ...models.quran_verses_uthmani_response_403 import QuranVersesUthmaniResponse403
from ...models.quran_verses_uthmani_response_404 import QuranVersesUthmaniResponse404
from ...models.quran_verses_uthmani_response_422 import QuranVersesUthmaniResponse422
from ...models.quran_verses_uthmani_response_429 import QuranVersesUthmaniResponse429
from ...models.quran_verses_uthmani_response_500 import QuranVersesUthmaniResponse500
from ...models.quran_verses_uthmani_response_502 import QuranVersesUthmaniResponse502
from ...models.quran_verses_uthmani_response_503 import QuranVersesUthmaniResponse503
from ...models.quran_verses_uthmani_response_504 import QuranVersesUthmaniResponse504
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
        "url": "/quran/verses/uthmani",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[
    Union[
        QuranVersesUthmaniResponse200,
        QuranVersesUthmaniResponse400,
        QuranVersesUthmaniResponse401,
        QuranVersesUthmaniResponse403,
        QuranVersesUthmaniResponse404,
        QuranVersesUthmaniResponse422,
        QuranVersesUthmaniResponse429,
        QuranVersesUthmaniResponse500,
        QuranVersesUthmaniResponse502,
        QuranVersesUthmaniResponse503,
        QuranVersesUthmaniResponse504,
    ]
]:
    if response.status_code == 200:
        response_200 = QuranVersesUthmaniResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = QuranVersesUthmaniResponse400.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = QuranVersesUthmaniResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = QuranVersesUthmaniResponse403.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = QuranVersesUthmaniResponse404.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = QuranVersesUthmaniResponse422.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = QuranVersesUthmaniResponse429.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = QuranVersesUthmaniResponse500.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = QuranVersesUthmaniResponse502.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = QuranVersesUthmaniResponse503.from_dict(response.json())

        return response_503

    if response.status_code == 504:
        response_504 = QuranVersesUthmaniResponse504.from_dict(response.json())

        return response_504

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[
    Union[
        QuranVersesUthmaniResponse200,
        QuranVersesUthmaniResponse400,
        QuranVersesUthmaniResponse401,
        QuranVersesUthmaniResponse403,
        QuranVersesUthmaniResponse404,
        QuranVersesUthmaniResponse422,
        QuranVersesUthmaniResponse429,
        QuranVersesUthmaniResponse500,
        QuranVersesUthmaniResponse502,
        QuranVersesUthmaniResponse503,
        QuranVersesUthmaniResponse504,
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
        QuranVersesUthmaniResponse200,
        QuranVersesUthmaniResponse400,
        QuranVersesUthmaniResponse401,
        QuranVersesUthmaniResponse403,
        QuranVersesUthmaniResponse404,
        QuranVersesUthmaniResponse422,
        QuranVersesUthmaniResponse429,
        QuranVersesUthmaniResponse500,
        QuranVersesUthmaniResponse502,
        QuranVersesUthmaniResponse503,
        QuranVersesUthmaniResponse504,
    ]
]:
    """Get Uthmani Script of ayah

     Get Uthmani script of ayah. Use query strings to filter results, leave all query string blank if you
    want to fetch Uthmani script of whole Quran.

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
        Response[Union[QuranVersesUthmaniResponse200, QuranVersesUthmaniResponse400, QuranVersesUthmaniResponse401, QuranVersesUthmaniResponse403, QuranVersesUthmaniResponse404, QuranVersesUthmaniResponse422, QuranVersesUthmaniResponse429, QuranVersesUthmaniResponse500, QuranVersesUthmaniResponse502, QuranVersesUthmaniResponse503, QuranVersesUthmaniResponse504]]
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
        QuranVersesUthmaniResponse200,
        QuranVersesUthmaniResponse400,
        QuranVersesUthmaniResponse401,
        QuranVersesUthmaniResponse403,
        QuranVersesUthmaniResponse404,
        QuranVersesUthmaniResponse422,
        QuranVersesUthmaniResponse429,
        QuranVersesUthmaniResponse500,
        QuranVersesUthmaniResponse502,
        QuranVersesUthmaniResponse503,
        QuranVersesUthmaniResponse504,
    ]
]:
    """Get Uthmani Script of ayah

     Get Uthmani script of ayah. Use query strings to filter results, leave all query string blank if you
    want to fetch Uthmani script of whole Quran.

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
        Union[QuranVersesUthmaniResponse200, QuranVersesUthmaniResponse400, QuranVersesUthmaniResponse401, QuranVersesUthmaniResponse403, QuranVersesUthmaniResponse404, QuranVersesUthmaniResponse422, QuranVersesUthmaniResponse429, QuranVersesUthmaniResponse500, QuranVersesUthmaniResponse502, QuranVersesUthmaniResponse503, QuranVersesUthmaniResponse504]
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
        QuranVersesUthmaniResponse200,
        QuranVersesUthmaniResponse400,
        QuranVersesUthmaniResponse401,
        QuranVersesUthmaniResponse403,
        QuranVersesUthmaniResponse404,
        QuranVersesUthmaniResponse422,
        QuranVersesUthmaniResponse429,
        QuranVersesUthmaniResponse500,
        QuranVersesUthmaniResponse502,
        QuranVersesUthmaniResponse503,
        QuranVersesUthmaniResponse504,
    ]
]:
    """Get Uthmani Script of ayah

     Get Uthmani script of ayah. Use query strings to filter results, leave all query string blank if you
    want to fetch Uthmani script of whole Quran.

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
        Response[Union[QuranVersesUthmaniResponse200, QuranVersesUthmaniResponse400, QuranVersesUthmaniResponse401, QuranVersesUthmaniResponse403, QuranVersesUthmaniResponse404, QuranVersesUthmaniResponse422, QuranVersesUthmaniResponse429, QuranVersesUthmaniResponse500, QuranVersesUthmaniResponse502, QuranVersesUthmaniResponse503, QuranVersesUthmaniResponse504]]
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
        QuranVersesUthmaniResponse200,
        QuranVersesUthmaniResponse400,
        QuranVersesUthmaniResponse401,
        QuranVersesUthmaniResponse403,
        QuranVersesUthmaniResponse404,
        QuranVersesUthmaniResponse422,
        QuranVersesUthmaniResponse429,
        QuranVersesUthmaniResponse500,
        QuranVersesUthmaniResponse502,
        QuranVersesUthmaniResponse503,
        QuranVersesUthmaniResponse504,
    ]
]:
    """Get Uthmani Script of ayah

     Get Uthmani script of ayah. Use query strings to filter results, leave all query string blank if you
    want to fetch Uthmani script of whole Quran.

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
        Union[QuranVersesUthmaniResponse200, QuranVersesUthmaniResponse400, QuranVersesUthmaniResponse401, QuranVersesUthmaniResponse403, QuranVersesUthmaniResponse404, QuranVersesUthmaniResponse422, QuranVersesUthmaniResponse429, QuranVersesUthmaniResponse500, QuranVersesUthmaniResponse502, QuranVersesUthmaniResponse503, QuranVersesUthmaniResponse504]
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
